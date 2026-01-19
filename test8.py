import pytest
from alltask import convert_rub_to_usd

def test_convert_rub_to_usd():
    assert convert_rub_to_usd(100) == 1.1

def test_convert_rub_to_usd_negative():
    with pytest.raises(ValueError):
        convert_rub_to_usd(-100)