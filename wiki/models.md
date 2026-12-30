# Models & Benchmarks

Capture publishes measured results for the vision quality-judge (**preliminary and directional**).

## Content-safety classifier

A safety classifier flags unsafe responses and is retrained as the product
changes. It is evaluated on an adversarial hold-out, watching recall and the
false-block rate together.

**Benchmark figures are temporarily withdrawn pending re-evaluation**; honest
numbers will be published once the current evaluation completes.

## Vision quality-judge

Every submission passes through an automated check that grades it against the capture spec (ground-level framing, real photo, no watermark, sharpness, exposure).

On a **45-sample labeled set**:

| Method | Raw accuracy | Balanced accuracy | False-accept rate |
|---|---|---|---|
| Capture judge | 71.1% | 83.8% | 32.5% |

Compared against reference-free image-quality baselines (ROC-AUC, accept vs reject):

| Metric | ROC-AUC |
|---|---|
| BRISQUE | 0.64 |
| NIQE | 0.78 |
| MUSIQ (KonIQ-10k) | 0.83 |

The judge clears the chance baseline on balanced accuracy (83.8%) and never rejects a good submission (accept-recall 100%), but it lets 32.5% of bad submissions through. With only 5 accept-class samples the balanced-accuracy range is wide (≈49%–91%), so treat this as a directional first result.

Full benchmarks, confidence intervals, and limitations are in the [public repository](https://github.com/chunli0x/capture_public).
