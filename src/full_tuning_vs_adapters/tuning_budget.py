"""Count trainable scalars for one bias-free linear layer, excluding frozen weights."""


def compare(inputs: int, outputs: int, rank: int, budget: int) -> dict:
    """Compare a dense update with two trainable low-rank factors."""
    if any(type(n) is not int or n <= 0 for n in (inputs, outputs, rank, budget)):
        raise ValueError("dimensions, rank and budget must be positive integers")
    if rank > min(inputs, outputs):
        raise ValueError("rank exceeds layer dimensions")
    full = inputs * outputs
    adapter = inputs * rank + rank * outputs
    return {"full": full, "adapter": adapter, "full_fits": full <= budget,
            "adapter_fits": adapter <= budget}
