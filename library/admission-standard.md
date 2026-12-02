# Orrery source admission standard v1.0

**Elite means fit for a job, not famous:** a named reader can use a specific piece of material to produce or review a concrete artifact, verify the result and detect at least one wrong result. We state exactly how much of that we verified. A source does not become elite because it is popular, comprehensive, attached to a prestigious institution or written by a vendor.

## Admission gates

1. **Authority:** Identify the maintainer or original publisher and the exact page, spec version or commit. No anonymous roundups or obsolete copies when the original is available.
2. **Rights and access:** The reference is freely readable and terms are respected. Keep reuse and fork claims separate from access. Runnable core material must state license, fixture provenance and setup cost, and work without paid accounts or credentials.
3. **A job and a handoff:** State the practitioner, decision, input, output and who uses the output next. A source must address a missing capability or supply materially stronger evidence than the incumbent.
4. **Proof and failure:** State the expected artifact, how to inspect it and one disconfirming check. A runnable core claim requires a clean run, negative cases and an exact revision. “Read,” “ran,” and “observed in independent use” are different statuses.
5. **Limits and freshness:** State scope, assumptions, failure modes and last check. Missing evidence is unknown, never a pass. Record a replacement or removal when the source drifts.
6. **User-loop proof:** An end-to-end track is field-proven only when a real intended user attempts a defined task, a maintainer records the observed outcome and what changed, a regression test or reasoned no-change decision is recorded, and a follow-up verifies the user outcome. Synthetic fixtures and green CI do not count as adoption.

## Placement rules

| Label | Deterministic rule |
|---|---|
| Core runnable | Gates 1–5 pass, including a clean run and a negative case. Gate 6 is separately tracked; unproven stays visible. |
| Core method | Gates 1–5 pass for a named, bounded application. Publish exact evidence path, success check and failure check; no claim the external source was executed. |
| Supporting | Useful for orientation or lookup, but a specific evidence or reproducibility gap remains, or the core already fills the job. Not on the default path. |
| Hold | Source, rights, scope or essential evidence is unknown or material competes without reducing the reader's work. No fork, redistribution or core placement. |

For each editorial scan record URL/revision, source type, role, disposition, reason, evidence level, check date, and rights evidence when reused. For additions, compare against what is already on the path. An addition should replace noise, not simply grow the count. Recheck pinned runnable material when updating pins and review core links and scope at least every 90 days. A second reviewer must be able to reproduce the decision from the record.

This version's [scan](source-review.json) checks source identity and placement, not independent execution of third-party code. [The Orrery worked example](../labs/01-evidence-to-decision/README.md) is the executable path.

[Back to the library](README.md)
