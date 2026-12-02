# DA.2 Data Products and Software Consumption

Deliver usable data products and verify that people can act on them.

**Decision:** Can a reader make the intended decision, explain why, and verify it from the data?

## Apply it

Name the user, decision, metric grain and freshness limit before building a report. Provide a metric definition, provenance and an accessible interpretation. Test whether a reader can reproduce the headline number, spot stale results and reach the right decision without coaching.

**Check your work:** A published metric definition, reproducible query, accessible output, and a documented reader test.

## Open-source GitHub materials

- **DA.2-R01** [Open Data Product Standard](https://github.com/bitol-io/open-data-product-standard/tree/5f54a17296c3f294ea40c949a2a5ef268c20eb6b) · [Apache-2.0](https://github.com/bitol-io/open-data-product-standard/blob/5f54a17296c3f294ea40c949a2a5ef268c20eb6b/LICENSE). Describe what a data product offers, where to access it and how to evaluate its fit.
- **DA.2-R02** [DuckDB](https://github.com/duckdb/duckdb/tree/d1621457be7ef9bc09f6ee518d0b1cb3220be921) · [MIT](https://github.com/duckdb/duckdb/blob/d1621457be7ef9bc09f6ee518d0b1cb3220be921/LICENSE). Build a local, reproducible SQL readout from files rather than requiring a warehouse account.
- **DA.2-R03** [Evidence](https://github.com/evidence-dev/evidence/tree/74babf6d2cdc3457049816c4e3191a766b7e3c4b) · [MIT](https://github.com/evidence-dev/evidence/blob/74babf6d2cdc3457049816c4e3191a766b7e3c4b/LICENSE). Use SQL and Markdown to publish a reviewable data story. Keep metric definitions and freshness visible.

## Primary references

- [dbt semantic models](https://docs.getdbt.com/docs/build/semantic-models) — Separate measures, entities and dimensions so consumers can reason about a metric and its joins.
- [W3C WCAG quick reference](https://www.w3.org/WAI/WCAG22/quickref/) — Check keyboard use, text alternatives and non-color cues in a report. Link accessible tabular data alongside charts.

[Back to the library](../../README.md) · [Cross-section exercise](../../practice.md)
