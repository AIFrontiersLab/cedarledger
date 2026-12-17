import pytest
from full_tuning_vs_adapters.tuning_budget import compare


def test_fixed_budget():
    assert compare(4096, 4096, 8, 65536) == {
        "full": 16777216, "adapter": 65536, "full_fits": False, "adapter_fits": True}
    result = compare(4096, 4096, 9, 65536)
    assert result["adapter"] == 73728
    assert not result["adapter_fits"]
    assert compare(4096, 4096, 9, 73728) == dict(result, adapter_fits=True)


def test_rectangular_layer():
    assert compare(3, 5, 2, 15) == {
        "full": 15, "adapter": 16, "full_fits": True, "adapter_fits": False}
    with pytest.raises(ValueError):
        compare(3, 5, 4, 15)
