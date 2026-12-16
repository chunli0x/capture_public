# Bond & Token

Capture uses a single token: **test USDC** on Solana devnet. The same token is used for the bond and for payouts.

## The bond

To earn, a reviewer deposits a USDC bond. The bond is collateral: it is at risk only if a reviewer farms.

The bond is a consequence, not a guarantee. What actually happens:

- **Disagree** — honest disagreement earns nothing. The bond is untouched.
- **Warn** — first strike: a warning, and the bond is frozen (not yet slashed).
- **Slash** — second strike: the bond is slashed.

## Payouts

Aligned reviews earn test USDC (a small base, scaled by agreement rate and level). "Can't tell" earns a smaller amount and is never penalized. Dissent earns nothing.

## A reviewer cannot earn before a bond and a liveness check

There is no path to test-USDC payout without a deposited bond and a completed liveness check. The sample review is read-only: it pays nothing and submits nothing.

## No production money

All USDC is a test token on devnet. There is no production money and no production claim.
