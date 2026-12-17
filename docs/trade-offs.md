# Trade-offs

## Selected: Adapter Techniques (LoRA)

LoRA is selected as the primary architecture because it freezes the pre-trained model weights and injects trainable low-rank decomposition matrices into the weight matrices of the transformer layers. This reduces the number of trainable parameters by up to 10,000x compared to Full Tuning, enabling training on consumer-grade hardware while maintaining performance parity in most downstream tasks.

## Built-in vs learned scoring

The lexical reference scorer is deterministic and dependency-free; learned scorers improve relevance at the cost of latency, cost, and reproducibility.

## Degrade vs fail

Non-critical stages degrade to protect availability; policy and answer assembly fail to protect correctness.
