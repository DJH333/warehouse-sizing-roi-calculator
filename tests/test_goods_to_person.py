from sizing.goods_to_person import required_peak_totes
from sizing.goods_to_person import required_peak_units
from sizing.goods_to_person import workstations_required
from sizing.goods_to_person import robot_fleet_size


def test_required_peak_totes():
    assert required_peak_totes(8000, 2.5, 8,
                               2, 1.6 ) == 2000


def test_required_peak_units():
    assert required_peak_units(8000, 2.5, 1.5,8,
                               2,1.6) == 3000


def test_workstations_required():
    assert workstations_required(3000, 350) == 9


def test_robot_fleet_size():
    assert robot_fleet_size(2000, 4, 300, 0.8) == 53