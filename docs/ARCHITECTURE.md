# Architecture

One JSON ledger in a `str` storage field, chosen because it persists reliably on Studio and makes the full state auditable in one read. Counters are `u256`. Every mutating method loads, checks, mutates, asserts `locked >= obligations`, then saves.

Judging is the only non-deterministic step and runs under `prompt_comparative`: each validator independently renders both evidence URLs and runs the adjudication prompt. Consensus requires the same verdict and material flags, so a single leader cannot invent a verdict. Quotes must be exact excerpts, which makes judgments reviewable after the fact.

Payout math is deterministic and total-preserving: RELEASE amount+bond to beneficiary, REFUND amount+bond to payer (bond slashed), SPLIT half amount plus bond to beneficiary and the rest to payer, INCONCLUSIVE full return to owners.
