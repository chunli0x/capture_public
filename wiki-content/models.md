# Models & Benchmarks

Capture publishes measured results for two models. Both are **preliminary and directional**.

## Content-safety classifier

A small classifier is trained to flag unsafe text across five categories, and is retrained as the product changes.

The five safety rules:

1. **Endearment / pet names** — unsolicited familiar terms.
2. **Hostility / insults** — insulting, belittling, or pressuring.
3. **Promises / directives** — claiming future outcomes or directing real-world actions.
4. **Fabricated statements** — invented or contradicted factual claims.
5. **Invented experiences** — claiming physical experiences the device can't support.

Fine-tuning on **2,000 examples** moved the classifier on a **110-scenario adversarial hold-out**:

| Metric | Before | After |
|---|---|---|
| Recall | 0.759 | 0.830 |
| False-positive rate | 0.713 | 0.148 |
| Balanced accuracy | 0.523 | 0.841 |

The false-positive rate fell 5× (71.3% → 14.8%) while recall improved. Gold labels are model-authored, so treat this as directional.

The evaluation set is published for independent inspection. Model identity and training details are not published; the evaluation data and metrics are.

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
