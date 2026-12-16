# Overview

## What Capture is

Capture is a mobile network that turns human review of robot-navigation scenes into labeled data. Reviewers look at navigation scenes and pick the safer option. Three reviewers see each pair, the majority pick is the label, and aligned reviews earn test USDC.

## Why human review

Robot-navigation systems need a human signal for what counts as *safe*. Capture produces that signal by asking reviewers to choose the safer option, then paying them only when they agree with the consensus of the other reviewers.

## What it is not

- **Not real money.** All USDC is a test token on Solana devnet.
- **Not a correctness oracle.** Majority agreement measures *agreement with other reviewers*, not ground truth.
- **Not age verification.** The 18+ gate is self-attested, not a cryptographic proof of age.

## Key facts

- **3 reviewers** per pair, **2/3 majority** decides.
- Reviewers deposit a **USDC bond** — slashable collateral.
- **Honest dissent** earns nothing but is never penalized.
- **"Can't tell"** is always allowed, never penalized.
- Built for **Android**; iOS in testing.

## The data

Every review resolves to a record you can audit: the pick, the consensus, whether it aligned, and the payout. If a review disagrees, the record says so.
