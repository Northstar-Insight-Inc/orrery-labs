# From invoice events to a release decision

**Status:** Runnable starter. Synthetic proof only; independent practitioner use not yet verified.

## What you will be able to do

Move a tiny data product from a repeatable source event through a governed invoice summary and a release check. The consumer is an operations lead deciding whether a batch is ready to release, not an engineer checking whether a script printed something.

## Before you start

Use Python 3.10+ and Git. No other packages, accounts, services or real records are required to run locally. Run commands from the repository root. The GitHub [fork route](https://github.com/Northstar-Insight-Inc/orrery-labs/fork) is optional; GitHub sign-in is required to fork. While this starter is under review, a default-branch-only fork may not contain it. A public pilot starts only after the default branch includes this page.

## Steps

1. **Produce:** Read [events.json](events.json). The event ID is immutable; exact replays add no new row. The same event ID with different payload is a contract failure.
2. **Govern:** In [pipeline.py](pipeline.py), the supplier roster, invoice key and event stream have different identities. Conflicting amounts and unknown suppliers stay out of the eligible total. Integer cents prevent currency rounding errors.
3. **Build and stage:** Run the four commands below. The release step is a local rehearsal: it rebuilds the expected report and promotes a matching candidate only if its evidence is fresh. A previous promoted copy remains unchanged on a refused promotion.
4. **Consume:** Read the promoted report and independently decide whether to release the batch. A report being safe to publish is not the same as its batch being safe to release.
5. **Improve:** Introduce an edge case as a new test first. Record an observed user outcome through [the feedback protocol](../../library/adoption.md). Keep synthetic tests separate from observed user use.

Use `python3` if `python` is not available on macOS or Linux, or `py -3` if that is how Python is installed on Windows. These commands use a local scratch folder, not a system-specific temporary path. Do not commit the generated files.

```sh
python -m unittest discover -s labs/01-evidence-to-decision -p "test_*.py"
python -c "from pathlib import Path; Path('orrery-output').mkdir(exist_ok=True)"
python labs/01-evidence-to-decision/pipeline.py build orrery-output/candidate.json
python labs/01-evidence-to-decision/pipeline.py verify-promote orrery-output/candidate.json orrery-output/release.json
```

## Check your work

Expect 1 eligible invoice, 10,000 cents eligible, 2 held invoices, 1 exact replay and the decision **HOLD**. The report identifies the snapshot digest, observation and as-of timestamps, reasons, and decision owner. Edit the candidate total and rerun promotion: it must fail without replacing the existing release. The negative tests also cover stale input, malformed rows, and conflicting event IDs.

If using GitHub Actions, the repository check should run these tests on pull requests, rehearse promotion and publish the verified JSON as a CI artifact. Artifact publication is not deployment to an environment, user adoption or financial authorization.

## Known limits

The clock, input and supplier roster are fixed for an offline reproducible exercise. There is no live endpoint, external deployment, approval system, real payment, identity data or runtime telemetry. The fixture deliberately omits revisions, FX, tax, partial acceptance and retention policy. A production deployment needs approval, identity, rollback, monitoring, and an independently observed practitioner test. Use [the library](../../library/README.md) when you need to replace a training simplification with a production control.
