from sizing.finance import upfront_cost
from sizing.finance import annual_savings
from sizing.finance import payback_period
from sizing.finance import roi
from pytest import approx


def test_upfront_cost():
    assert upfront_cost(53, 40000, 9,
                        60000, 500000) == 3160000


def test_annual_savings():
    assert annual_savings(25, 8,2, 28,
                          9, 1, 300) == 2150400


def test_payback_period():
    assert payback_period(3160000, 2150400) == approx(1.47, abs=0.01)

def test_payback_period_zero_savings():
    assert payback_period(3160000, 0) is None

def test_payback_period_negative_savings():
    assert payback_period(3160000, -5000) is None


def test_roi():
    assert roi(3, 2150400, 3160000) == approx(104.2, abs=0.1)

def test_roi_zero_initial_cost():
    assert roi(3, 2150400, 0) is None