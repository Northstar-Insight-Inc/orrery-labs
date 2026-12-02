"""Offline synthetic event-to-report release rehearsal. Standard library only."""
import argparse
import hashlib
import json
from datetime import datetime, timedelta, timezone
from pathlib import Path
from tempfile import NamedTemporaryFile

HERE = Path(__file__).resolve().parent
FIXED_AS_OF = "2026-01-01T13:00:00Z"
EVENT_FIELDS = {"event_id", "invoice_id", "supplier_id", "amount_cents"}


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False)


def utc(value):
    if not isinstance(value, str) or not value.endswith("Z"):
        raise ValueError("timestamp must be UTC with Z suffix")
    return datetime.fromisoformat(value[:-1] + "+00:00").astimezone(timezone.utc)


def make_report(snapshot, as_of):
    if not isinstance(snapshot, dict) or set(snapshot) != {"observed_at", "suppliers", "events"}:
        raise ValueError("invalid snapshot fields")
    age = utc(as_of) - utc(snapshot["observed_at"])
    suppliers, events = snapshot["suppliers"], snapshot["events"]
    if not isinstance(suppliers, list) or not all(isinstance(s, str) and s for s in suppliers):
        raise ValueError("invalid supplier roster")
    if not isinstance(events, list) or not events:
        raise ValueError("at least one event is required")
    seen, amounts, replays = {}, {}, 0
    for row in events:
        if not isinstance(row, dict) or set(row) != EVENT_FIELDS:
            raise ValueError("invalid event fields")
        if any(not isinstance(row[k], str) or not row[k] for k in EVENT_FIELDS - {"amount_cents"}):
            raise ValueError("invalid event identity")
        amount = row["amount_cents"]
        if type(amount) is not int or amount <= 0:
            raise ValueError("amount_cents must be a positive integer")
        key = row["event_id"]
        payload = (row["supplier_id"], row["invoice_id"], amount)
        if key in seen:
            if seen[key] != payload:
                raise ValueError("one event ID has different payloads")
            replays += 1
            continue
        seen[key] = payload
        amounts.setdefault(payload[:2], set()).add(amount)
    held, eligible = [], []
    for (supplier, invoice), values in sorted(amounts.items()):
        reasons = []
        if supplier not in suppliers:
            reasons.append("unknown_supplier")
        if len(values) != 1:
            reasons.append("amount_conflict")
        if reasons:
            held.append({"supplier": supplier, "invoice": invoice, "reasons": reasons})
        else:
            eligible.append(values.copy().pop())
    fresh = timedelta(0) <= age <= timedelta(hours=24)
    return {
        "schema_version": 1, "synthetic": True, "owner": "Operations lead",
        "source_sha256": hashlib.sha256(canonical(snapshot).encode()).hexdigest(),
        "observed_at": snapshot["observed_at"], "as_of": as_of, "fresh": fresh,
        "eligible_invoices": len(eligible), "eligible_total_cents": sum(eligible),
        "exact_replays": replays, "held_invoices": held,
        "batch_decision": "BLOCKED_STALE_OR_FUTURE" if not fresh else "HOLD" if held else "RELEASE_ELIGIBLE",
    }


def write_json(path, obj):
    pending = None
    try:
        with NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent, delete=False) as tmp:
            pending = Path(tmp.name)
            tmp.write(json.dumps(obj, indent=2, sort_keys=True) + "\n")
        pending.replace(path)
    finally:
        if pending is not None:
            pending.unlink(missing_ok=True)


def promote(snapshot, as_of, candidate, destination):
    if candidate.resolve() == destination.resolve():
        raise ValueError("candidate and release files must differ")
    expected = make_report(snapshot, as_of)
    if not expected["fresh"]:
        raise ValueError("evidence is not fresh")
    if canonical(json.loads(candidate.read_text(encoding="utf-8"))) != canonical(expected):
        raise ValueError("candidate differs from the reproducible report")
    write_json(destination, expected)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["build", "verify-promote"])
    parser.add_argument("candidate", type=Path)
    parser.add_argument("release", type=Path, nargs="?")
    parser.add_argument("--as-of", default=FIXED_AS_OF)
    args = parser.parse_args()
    if (args.command == "verify-promote") != (args.release is not None):
        parser.error("give a release path only with verify-promote")
    snapshot = json.loads((HERE / "events.json").read_text(encoding="utf-8"))
    try:
        if args.command == "build":
            write_json(args.candidate, make_report(snapshot, args.as_of))
        else:
            promote(snapshot, args.as_of, args.candidate, args.release)
    except (ValueError, OSError) as exc:
        parser.exit(1, "REFUSED: " + str(exc) + "\n")


if __name__ == "__main__":
    main()
