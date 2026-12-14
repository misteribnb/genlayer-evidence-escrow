# EvidenceEscrow

Bonded escrow on GenLayer, adjudicated from live public evidence by validator consensus. Built by MisteriBNB (GenLayer Portal), wallet `0xd61DBd798DE3961d5128fc2581af8b9B297475cD`, X @Go099x.

## Why this exists
Ordinary escrow needs a trusted human arbiter. EvidenceEscrow replaces the arbiter with a checkable rule: criteria written at funding time, two independent public evidence URLs, validators who fetch both pages live and must quote exact excerpts, an appeal window with fresh evidence, and a solvency invariant enforced on every state change.

## State machine
`CREATED -> PARTIALLY_FUNDED -> FUNDED -> EVIDENCE_SUBMITTED -> APPEAL_WINDOW -> RELEASED | REFUNDED_BOND_SLASHED | SPLIT_SETTLED | INCONCLUSIVE_RETURNED`

- Payer locks `amount`, beneficiary locks `bond`. Overfunding is rejected.
- Either party submits two distinct https evidence URLs.
- `judge()` fetches both live, treats page text as untrusted data, and returns RELEASE, REFUND, SPLIT, or INCONCLUSIVE with reasoning, verbatim quotes, and flags (injection, conflict, stale, ambiguous).
- One appeal inside the window re-judges from fresh evidence.
- `finalize()` after the window pays entitlements from the locked pool. REFUND slashes the bond to the payer. INCONCLUSIVE returns both sides whole, so ambiguity never confiscates funds.
- Duplicate claims are blocked by a payer+beneficiary+criteria fingerprint.
- Invariant on every mutation: `locked >= obligations`, and payout per case equals amount+bond exactly.

## Honest limits
Testnet only. Criteria quality decides outcome quality; vague criteria end INCONCLUSIVE by design. Evidence must be public https pages validators can render. Timestamps are caller-supplied logical time for testnet rehearsal, so a production version should bind them to chain time. This is a builder primitive, not audited financial software.

## Layout
- `contracts/evidence_escrow.py` GenVM v0.6 Intelligent Contract
- `docs/ARCHITECTURE.md`, `docs/THREAT_MODEL.md`
- `examples/cases.json` labeled sample cases (normal, injection, conflict, stale, duplicate, ambiguous, appeal)
- `tests/test_invariants.py` offline invariant and payout tests
- `index.html` demo page, sample data labeled as sample

## Status
Not deployed yet. Deployment and on-chain proof will be added here after the first testnet run. No mainnet, no real funds.
