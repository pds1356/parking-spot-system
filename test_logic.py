from datetime import datetime
from parking import is_overlapping, calculate_overstay_fee


def test_overlapping_windows_clash():
    assert is_overlapping(
        datetime(2026, 12, 23, 14, 0), datetime(2026, 12, 23, 15, 0),
        datetime(2026, 12, 23, 14, 30), datetime(2026, 12, 23, 15, 30),
    )


def test_back_to_back_is_allowed():
    assert not is_overlapping(
        datetime(2026, 12, 23, 14, 0), datetime(2026, 12, 23, 15, 0),
        datetime(2026, 12, 23, 15, 0), datetime(2026, 12, 23, 16, 0),
    )


def test_fee_is_zero_when_on_time():
    end = datetime(2026, 12, 23, 15, 0)
    assert calculate_overstay_fee(end, datetime(2026, 12, 23, 15, 0)) == 0


def test_fee_for_exactly_one_block():
    end = datetime(2026, 12, 23, 15, 0)
    assert calculate_overstay_fee(end, datetime(2026, 12, 23, 15, 15)) == 50


def test_fee_rounds_up_to_next_block():
    end = datetime(2026, 12, 23, 15, 0)
    assert calculate_overstay_fee(end, datetime(2026, 12, 23, 15, 16)) == 100
