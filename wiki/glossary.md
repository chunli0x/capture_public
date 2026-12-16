# Glossary

Named terms, invariants, and a worked example.

## Terms

- **Reviewer** — a person who reviews navigation scenes and picks the safer option.
- **Pair** — one navigation scene with a set of action options, shown to reviewers.
- **Pick** — a reviewer's chosen safer option.
- **Consensus** — the majority pick across the three reviewers of a pair (2/3).
- **Aligned** — a review that matches the consensus.
- **Dissent** — a review that disagrees with consensus. Earns nothing, unpenalized.
- **Can't tell** — the "not sure" answer. Always allowed, never penalized.
- **Agreement rate** — how often a reviewer agrees with consensus.
- **Bond** — the USDC a reviewer deposits to back their reviews; slashable collateral.
- **Warn** — first strike: a warning; bond frozen.
- **Slash** — second strike: bond slashed.
- **Level** — Scout → Regular → Veteran → Expert → Pathfinder; driven by agreement rate.
- **Liveness check** — an on-device check that a real person is present.
- **Quality-judge** — the automated check that grades each submission against the capture spec.
- **Merkle anchor** — an on-chain commitment to a resolved batch of reviews.

## Invariants

- Honest dissent is never slashed. The only penalty for disagreeing is zero payout.
- "Can't tell" is never penalized.
- Consensus is 2/3 of three reviewers. A near-tie reroutes to more reviewers — no forced result.
- A reviewer cannot earn test USDC without a deposit bond and a liveness check.
- Test USDC never has real-world value.

## Worked example

A reviewer deposits a 10 test-USDC bond, passes liveness and the 10 known-consensus pairs, then reviews a pair where the majority pick is "go left".

- The reviewer picks **"go left"** → aligned, earns test USDC.
- The reviewer picks **"go right"** → dissent, earns nothing, bond untouched.
- The reviewer picks **"Can't tell"** → earns a small amount, never penalized.

The bond is never touched by any of these — it is at risk only after a warn, then a slash.
