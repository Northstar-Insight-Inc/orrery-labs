# DM.2 Data Governance

Data architecture: clean, normalized and governed data within systems.

**Decision:** Who owns the data, what makes it trustworthy, and what is permitted?

## Apply it

Define the grain, keys and relationships before normalizing. Separate transaction facts from master data. Declare ownership, retention, access and quarantine rules; capture lineage and reject broken keys before release. Document any deliberate denormalization in the consumption layer.

**Check your work:** A source-to-target map, contract, named steward, integrity tests, and one lineage record.

## Open-source GitHub materials

- **DM.2-R01** [Open Data Contract Standard](https://github.com/bitol-io/open-data-contract-standard/tree/7c7597ee04ec58f67ea4a9cbcddab2043ff7d01f) · [Apache-2.0](https://github.com/bitol-io/open-data-contract-standard/blob/7c7597ee04ec58f67ea4a9cbcddab2043ff7d01f/LICENSE). Give producer and consumer a consistent way to describe schema, quality and support expectations.
- **DM.2-R02** [OpenLineage](https://github.com/OpenLineage/OpenLineage/tree/da84ec47ed36756d9eac95e312268f4abb2a2764) · [Apache-2.0](https://github.com/OpenLineage/OpenLineage/blob/da84ec47ed36756d9eac95e312268f4abb2a2764/LICENSE). Emit and inspect job, run and dataset evidence; instrumentation is still needed for every hop.

## Primary references

- [PostgreSQL: Constraints](https://www.postgresql.org/docs/current/ddl-constraints.html) — Make keys, relationships and valid ranges executable; do not rely on a spreadsheet convention.
- [W3C DCAT 3](https://www.w3.org/TR/vocab-dcat-3/) — Describe discoverable datasets and distributions; a catalog record is not evidence of data quality.
- [Great Expectations documentation](https://docs.greatexpectations.io/) — Pair quality checks with explicit failure handling and evidence a steward can inspect.

[Back to the library](../../README.md) · [Cross-section exercise](../../practice.md)
