# Orrery Open Resource Library

**Build one data product from source to decision, then improve it with real user evidence.** The four sections are reference shelves, not four independent curricula.

[Run the starter](../labs/01-evidence-to-decision/README.md) · [Fork Orrery Labs](https://github.com/Northstar-Insight-Inc/orrery-labs/fork) · [Report an edge case](adoption.md)

| Handoff | Use this to decide | Carry this forward |
|---|---|---|
| **1. Produce** | [DM.1 Data Production](01-data-management/01-data-production/README.md) and [CloudEvents](https://github.com/cloudevents/spec/tree/5391e18c64aafafddcf7ba078e40e07d48352fb1). | Replayable event and source identity → data steward. |
| **2. Govern** | [DM.2 Data Governance](01-data-management/02-data-governance/README.md) and [Open Data Contract Standard](https://github.com/bitol-io/open-data-contract-standard/tree/7c7597ee04ec58f67ea4a9cbcddab2043ff7d01f). | Keys, steward, quality/freshness rules and quarantine behavior → developer. |
| **3. Build, verify and release** | [DA.1 Software Development](02-data-analytics/01-software-development/README.md), the starter's actual tests, and [Google SRE on canarying releases](https://sre.google/workbook/canarying-releases/). | Commit and test evidence, verified candidate and promotion or refusal → release reviewer and consumer. |
| **4. Consume** | [DA.2 Data Products and Software Consumption](02-data-analytics/02-data-products-and-software-consumption/README.md) and [Open Data Product Standard](https://github.com/bitol-io/open-data-product-standard/tree/5f54a17296c3f294ea40c949a2a5ef268c20eb6b). | A defined metric, traceable data, and what an operations lead can or cannot decide → product owner. |
| **5. Learn and repeat** | [GOV.UK moderated usability testing](https://www.gov.uk/service-manual/user-research/using-moderated-usability-testing) and [Orrery's feedback loop](adoption.md). | User attempt, observed blocker, fix or no-change rationale, test, and retest → next release. |

## The test for inclusion

The [admission standard](admission-standard.md) defines what “elite” means and what disqualifies a source. The [scan](source-review.json) separates five core methods from supporting material and records why each source belongs. The [provenance register](sources.json) records the original source pins and licenses. Core methods are not claims that Orrery ran third-party software. The [paper exercise](practice.md) remains an optional no-code entry point.

No paid account is needed to run the starter locally. No third-party source is vendored here, and a pinned upstream is not a Northstar-owned fork. The starter's artifact promotion rehearses a release decision; it is not a production deployment or proof of field adoption.
