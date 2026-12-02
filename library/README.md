# Orrery Open Resource Library

Start with a real decision. Use a primary source to choose a design, then produce evidence a second person can check. This library is free to read and independent of any tool vendor.

| Section | Decision area | Deliverable |
|---|---|---|
| [DM.1 Data Production](01-data-management/01-data-production/README.md) | Systems architecture, systems engineering and systems management | A context diagram, architecture decision, event contract, freshness objective, and replay evidence. |
| [DM.2 Data Governance](01-data-management/02-data-governance/README.md) | Data architecture: clean, normalized and governed data within systems | A source-to-target map, contract, named steward, integrity tests, and one lineage record. |
| [DA.1 Software Development](02-data-analytics/01-software-development/README.md) | Design, build, test and release analytics software | A versioned interface, fixture-backed tests, release evidence and, if AI is used, an error analysis and human override. |
| [DA.2 Data Products and Software Consumption](02-data-analytics/02-data-products-and-software-consumption/README.md) | Deliver usable data products and verify that people can act on them | A published metric definition, reproducible query, accessible output, and a documented reader test. |

**Data Management: data as a product.** [DM.1 and DM.2](01-data-management/README.md) cover how it is produced, owned and governed.

**Data Analytics: data products.** [DA.1 and DA.2](02-data-analytics/README.md) cover how software is built and how people use its output to make a decision.

Start with the [cross-section exercise](practice.md). Use the [source register](sources.json) for original publishers, exact GitHub revisions, license evidence and copy status.

## How a source earns a place

1. It comes from the maintainer, standards body or original publisher.
2. It answers a specific practitioner question and supports a checkable artifact. Popularity is not a criterion.
3. GitHub material is pinned to a reviewed source location and root license. Per-file notices and third-party material still need checking before reuse.
4. Fork only when Orrery needs a maintained teaching copy or intends to contribute changes. Keep upstream history and notices; record the fork URL and verified parent in the source register. The register's `upstream-pinned` status is not a claimed Northstar fork. External books, standards and mixed-rights courses stay linked unless reproduction rights are verified separately.

Orrery owns its editorial guides, not the linked works. No third-party source is vendored here. Referencing an upstream is not a security audit or a claim that its software was run.
