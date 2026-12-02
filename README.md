# Orrery Labs

**Learn it. Build it. Put it to work.**

Orrery Labs is the free, open-source lab collection from [Orrery](https://orrery.online/), a Northstar Insight, Inc. initiative. Each lab teaches a real, working skill, the kind usually locked behind paid courses and certificates, with steps you can follow on your own machine and results a second person can check.

There is no account to create and nothing to pay. We collect no usage data.

## Start with one build

[Run an offline data product](labs/01-evidence-to-decision/README.md) to get from replayed source events to a verified invoice decision, then [fork Orrery Labs](https://github.com/Northstar-Insight-Inc/orrery-labs/fork) and [report a blocker or edge case](library/adoption.md) if you choose. See the [admission standard](library/admission-standard.md) for why a resource makes the cut.

## What is here

| Folder | What it holds |
|---|---|
| [`library/`](library/README.md) | Curated open resources for data production, governance, software development and consumption. |
| [`labs/`](labs/README.md) | Hands-on learning labs. Each has outcomes, steps, a way to check your work, and its known limits. |
| [`builds/`](builds/README.md) | One small open-source tool each quarter, built to take a repeated manual job off a team's plate. |
| [`tools/`](tools/check_labs.py) | The structure check that runs on every change. |

## The standard every lab meets

- **It produces a result you can check.** A fresh reader follows the steps and gets the outcome described in "Check your work".
- **It shows what fails, as well as what passes.** Each lab includes at least one example that should fail and explains why.
- **It runs on free, local tools.** No paid subscription or AI account is required to finish a lab.
- **It uses synthetic data only.** No real person's records appear in this repository.
- **It is honest about its limits.** Every lab says what it does not cover.

## 2027 builds roadmap

| Quarter | Build | Job it should take off your plate | Status |
|---|---|---|---|
| Q1 | [Request Proof Kit](builds/request-proof-kit.md) | Count a confirmed request once, even if it arrives twice. | Planned |
| Q2 | [Outcome Proof Scorecard](builds/outcome-proof-scorecard.md) | Compare work by verified results instead of activity. | Planned |
| Q3 | [Handoff Reconciler](builds/handoff-reconciler.md) | Find missing, duplicate or conflicting records across two exports. | Planned |
| Q4 | [Vendor Exit Drill](builds/vendor-exit-drill.md) | Check that a neutral export can be used by a replacement tool. | Planned |

This is a roadmap. Code arrives with each reviewed release, and scopes may change if a build does not remove a step people actually need to remove.

## License

- Code is under the [MIT License](LICENSE).
- Lab text, guides and other written content are under [Creative Commons Attribution 4.0](LICENSE-CONTENT) (CC BY 4.0). You may use, adapt and teach from them, including commercially, as long as you credit "Orrery Labs, Northstar Insight, Inc." and link back here.

## Taking part

Read [CONTRIBUTING](CONTRIBUTING.md) to propose or improve a lab. Everyone here follows the [Code of Conduct](CODE_OF_CONDUCT.md). To report a security problem, see [SECURITY](SECURITY.md).

The repository was renamed from `orrery-open-builds` on 26 Nov 2026. Old links redirect here.
