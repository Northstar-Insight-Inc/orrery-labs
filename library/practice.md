# Practice: Can the operations lead release this invoice batch?

This is an original Orrery paper exercise. Use only the synthetic inputs below; no account or software is required. Extensions can be done locally.

## Inputs

| Event ID | Invoice | Supplier | Amount in USD | Observation |
|---|---|---|---:|---|
| EVT-01 | INV-7 | SUP-A | 100 | Original event |
| EVT-01 | INV-7 | SUP-A | 100 | Exact replay of the same event |
| EVT-02 | INV-8 | SUP-A | 150 | Original event |
| EVT-03 | INV-8 | SUP-A | 155 | Different event, same invoice; no approved revision |
| EVT-04 | INV-9 | SUP-B | 80 | Supplier missing from supplier master |

Assume the only known supplier is SUP-A, invoice identity is supplier plus invoice number, a batch is fresh for 24 hours, and event time is known. There is no legitimate invoice update unless a separate authorized revision exists.

## Work through the four sections

1. **DM.1:** Draw source, ingest, steward queue and read-only summary. Define the authoritative source and prove replay does not create another accepted invoice.
2. **DM.2:** Specify a typed event contract and normalize events, invoices and suppliers into separate records. State who may resolve conflicts and how to preserve the original evidence.
3. **DA.1:** Write checks for exact replay, conflicting amount, unknown supplier and stale evidence. Keep outcome rules deterministic; do not ask an AI model to guess the correct amount.
4. **DA.2:** Design a summary that shows the qualified count and total, unresolved exceptions, evidence timestamp and action owner. Ask another reader to make the release decision using only that summary and linked evidence.

## Answer key

The replay adds no invoice. INV-8 is held as one conflict, not arbitrarily resolved to either amount. INV-9 is held for an unknown supplier. Qualified: **1 invoice, $100**. Exceptions: **2 invoices**. Do not present the batch as clean. When evidence is stale, mark release status unknown or blocked until refreshed. No one initiates payment as part of this exercise.

**Limit:** This is a toy case, not an accounting integration, payment policy or test of compliance. A real implementation must handle valid amendments, currencies, partial acceptance, cutoffs, authorized overrides and audit retention.
