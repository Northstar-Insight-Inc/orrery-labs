# DM.1 Data Production

Systems architecture, systems engineering and systems management.

**Decision:** How will reliable data be produced, recovered, and handed off?

## Apply it

Draw the producer-to-consumer boundary, name the system of record, and record one design tradeoff. Define event identifiers, freshness, replay, ownership and a failure mode. Test that a duplicate message does not create a duplicate record and a failed batch can be replayed.

**Check your work:** A context diagram, architecture decision, event contract, freshness objective, and replay evidence.

## Open-source GitHub materials

- **DM.1-R01** [CloudEvents](https://github.com/cloudevents/spec/tree/5391e18c64aafafddcf7ba078e40e07d48352fb1) · [Apache-2.0](https://github.com/cloudevents/spec/blob/5391e18c64aafafddcf7ba078e40e07d48352fb1/LICENSE). Define a portable event envelope. It does not prescribe ordering or deduplication; the producing system must make those decisions.

## Primary references

- [NASA Systems Engineering Handbook](https://www.nasa.gov/reference/systems-engineering-handbook/) — Use the technical process chapters for requirements, interfaces, verification and validation.
- [SEBoK](https://sebokwiki.org/) — Use the technical management knowledge area to plan risk, decisions, configuration control and reviews.
- [arc42 architecture template](https://github.com/arc42/arc42-template) — Use its architecture views to explain boundaries, deployment, quality scenarios and risks. Link-only here; the template is CC BY-SA 4.0.
- [Google Site Reliability Engineering](https://sre.google/sre-book/table-of-contents/) — Start with service-level objectives and data processing pipelines; turn a freshness promise into a signal with an owner.
- [Data Engineering Zoomcamp](https://github.com/DataTalksClub/data-engineering-zoomcamp) — Compare batch and streaming approaches; start with the orchestration and ingestion exercises. Course materials are linked, not republished.

[Back to the library](../../README.md) · [Cross-section exercise](../../practice.md)
