# Measure whether the library helps builders

**Reader route:** Orrery Open Builds → this repository → [run the starter](../labs/01-evidence-to-decision/README.md) → [fork the repository](https://github.com/Northstar-Insight-Inc/orrery-labs/fork) when useful → [voluntarily report an outcome or edge case](https://github.com/Northstar-Insight-Inc/orrery-labs/issues/new).

A site release should lead with the runnable lab, not a directory of categories. Verify the signed-out phone and desktop paths from Open Builds to the lab and to GitHub's fork screen before claiming that handoff is live. Reading and cloning are possible without creating an Orrery account; creating a GitHub fork requires a GitHub account. On a fork, enable Actions if GitHub asks before expecting a run.

| Signal | What to record | What it does not prove |
|---|---|---|
| Reach | Available GitHub aggregate visits, unique visitors and top referrers for a recurring seven-day period from [GitHub Traffic](https://docs.github.com/en/repositories/viewing-activity-and-data-for-your-repository/viewing-traffic-to-a-repository). Record the date range, collection time and missing fields. | Traffic alone does not establish comprehension or attributable site conversions. |
| Reuse | Snapshot GitHub fork totals at matched times; keep net change separate from unique clones. Attribute an individual fork to Orrery only with opt-in evidence. | Clones may be automation; a fork is intent, not a successful build. No visitor-to-fork conversion rate without a defensible same-cohort numerator and denominator. |
| Activation | In a consented task, did the practitioner produce the expected artifact without coaching? Record attempts, successes, blockers and median elapsed time among successes. | Self-selected trials are not representative of all readers. |
| Field use | Count distinct practitioners who voluntarily demonstrate an adapted artifact or a real decision it informed. Keep self-report separate from directly observed use. | No number is inferred from stars, visits or forks. |
| Learning | Count reproducible user edge cases, changes traced to them and confirmed retests. Track the time from reproducible report to verified improvement. | Closing an issue is not proof the user can now do the job. |

No new tracker, cookies, identity matching or runtime telemetry. GitHub's own aggregate counters are separate from voluntary submissions. Never request customer records, secrets, contact details or other personal information through a public issue; use synthetic/minimized examples only. Keep any consented research record private and share only aggregate outcomes, with small-sample caveats. Missing is not zero.

**First test:** recruit five intended readers, including an analyst and a data engineer. Pilot target, not a benchmark: four of five produce the correct first artifact uncoached within 20 minutes, and a practitioner contributes one reproducible edge case. Collect baseline before making growth claims. Five trials are useful discovery, not statistical proof. No reader results or live website instrumentation are claimed here.

## Close the loop each week

A maintainer logs the revision, task, evidence type, failure, user consequence and owner. Reproduce the smallest failing case with synthetic data. Decide **fix / investigate / decline** and why. For fixes, write the failing check first; ship the revision through CI and the artifact-release gate, then ask the participant to retry the same task. Record the result as confirmed, unsuccessful or unverified. Remove or rewrite any core reference that repeatedly fails to help users progress.

[Back to the library](README.md)
