# Architecture & Privacy

## High-level

```
Android client
    → scoring API (calibration, three-reviewer consensus, agreement ladder)
    → Solana settlement (USDC bond escrow, warn/slash, treasury)
```

A **Merkle anchor** commits each resolved batch on-chain. A Solana program on devnet holds the bond escrow and settlement, and is verifiable on-chain.

## What runs on-device

Two checks run entirely on the phone, before anything is submitted:

1. **Capture-spec check** — grades the frame for ground-level framing, sharpness, exposure, and the absence of a watermark.
2. **Liveness check** — confirms a real person is present.

Raw frames are not written to storage as part of this path.

## What leaves the device

Three things cross the network, nothing more:

1. Frame metadata,
2. the review pick,
3. a liveness digest.

The raw frame, the processed image, and intermediate buffers stay on the device. No photos or video are transmitted.

## No location, no IP

Capture does not store your IP address or location. The wallet is your identity; raw frames and device data never leave the phone.

## Privacy & terms

- [Privacy policy](https://capture.fun/privacy.html)
- [Terms](https://capture.fun/terms.html)
