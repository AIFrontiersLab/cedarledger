# ADR 0009: Select Adapter Techniques (LoRA)

- Status: accepted

## Context

Several approaches were compared during design review.

## Decision

LoRA is selected as the primary architecture because it freezes the pre-trained model weights and injects trainable low-rank decomposition matrices into the weight matrices of the transformer layers. This reduces the number of trainable parameters by up to 10,000x compared to Full Tuning, enabling training on consumer-grade hardware while maintaining performance parity in most downstream tasks.

## Consequences

Alternatives are documented in docs/trade-offs.md.
