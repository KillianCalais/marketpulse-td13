import pytest

from analytics import calculate_average_close


def test_average_close_known_value():
    prices = [{"close": 100.0}, {"close": 105.0}, {"close": 110.0}]
    assert calculate_average_close(prices) == pytest.approx(105.0)


def test_average_close_empty_raises():
    with pytest.raises(ValueError):
        calculate_average_close([])
