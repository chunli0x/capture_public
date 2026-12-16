# How It Works

The loop: **Onboard → Deposit a USDC bond → Review → Settle.**

## 1. Onboard

Complete a liveness check, then pass 10 known-consensus pairs before you can deposit a bond or earn.

- **Liveness check** — an on-device face check that confirms a real person is present. Facial landmarks are processed on-device; no photos or video leave the phone.
- **10 known-consensus pairs** — you review 10 pairs with a known majority answer before earning. This calibrates you to the task.

## 2. Deposit a USDC bond

Deposit USDC to unlock paid reviewing. Your bond is the collateral at risk if you farm. It is held, not spent — it can be slashed only after a warning and a second strike.

## 3. Review

Review robot-navigation scenes and pick the safer option. For example: *"The robot wants to reach the door — go left or go right?"* "Can't tell" is always allowed and never penalized.

## 4. Settle

Three reviewers see each pair; the **2/3 majority pick** wins.

- **Aligned** reviewers earn test USDC.
- **Dissenting** reviewers earn nothing — that is the whole penalty for honest disagreement.
- **Farming** (systematic dissent) is warned, then slashed.

A **Merkle anchor** commits each resolved batch on-chain.
