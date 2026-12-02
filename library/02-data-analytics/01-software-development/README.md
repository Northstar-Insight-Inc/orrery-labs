# DA.1 Software Development

Design, build, test and release analytics software.

**Decision:** Can another engineer reproduce and verify this change without the original author?

## Apply it

Version the interface, fixtures and acceptance conditions. Establish a deterministic baseline; where AI is useful, evaluate it separately on held-out cases with an explicit abstain path. Run both positive and negative tests before release, and record rollback and compatibility decisions.

**Check your work:** A versioned interface, fixture-backed tests, release evidence and, if AI is used, an error analysis and human override.

## Open-source GitHub materials

- **DA.1-R01** [The Carpentries: Version Control with Git](https://github.com/swcarpentry/git-novice/tree/ae48b336d0b820525f8370262d10b745ec3e99ad) · [CC BY 4.0 (lessons); MIT (software, unless noted)](https://github.com/swcarpentry/git-novice/blob/ae48b336d0b820525f8370262d10b745ec3e99ad/LICENSE.md). Practice versioning, reviewing changes and recovering a reproducible baseline.

## Primary references

- [OpenAPI Specification 3.2.1](https://spec.openapis.org/oas/v3.2.1.html) — Describe an HTTP interface before integrating it. Choose a spec version your tooling actually supports.
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) — Specify intended use, harms, oversight and a way to measure risk; the framework does not certify a product.
- [Full Stack Deep Learning LLM Bootcamp](https://fullstackdeeplearning.com/llm-bootcamp/) — Study evaluation and deployment patterns; check current tooling independently rather than treating a course example as current production guidance.

[Back to the library](../../README.md) · [Cross-section exercise](../../practice.md)
