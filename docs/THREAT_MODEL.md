# Threat model

- Prompt injection in evidence pages: fetched text is framed as untrusted data, instructions inside pages are explicitly ignored, and injection is a reported flag. Two independent sources must agree.
- Conflicting sources: material conflict forces INCONCLUSIVE, funds return whole.
- Stale evidence: criteria should name a freshness window; stale flags force INCONCLUSIVE.
- Duplicate claims: fingerprint of payer, beneficiary, and normalized criteria can be used once.
- Ambiguous criteria: minimum length at creation, INCONCLUSIVE at judging, never a guessed confiscation.
- Insolvency: invariant asserted on every save; per-case payout equals locked funds exactly; overfunding rejected.
- Appeal abuse: one appeal, inside the window only, fresh evidence required.
- Known limits: caller-supplied logical timestamps on testnet; evidence pages can change after judging, mitigated by stored verbatim quotes; no audit, testnet only.
