import pytest

from lumberjack.strategy import Tree, choose_side, interval_for, read_positions


def test_taps_opposite_of_lowest_branch():
    assert choose_side([("L", 83), ("R", 165)], "R") == "L"
    assert choose_side([("R", 120), ("L", 203)], "L") == "R"


def test_keeps_side_without_nearby_branch():
    assert choose_side([("L", 83)], "R") == "R"


def test_positions_rejected_while_animating():
    assert read_positions([("L", 145)]) is None
    assert read_positions([("L", 83), ("R", 165)]) == [("L", -2), ("R", 0)]


def test_each_branch_covers_two_taps():
    tree = Tree()
    tree.reset([("R", 0), ("L", -2)], 0)
    sides = [tree.side_for(n, "R") for n in range(1, 5)]
    assert sides == ["L", "L", "R", "R"]
    assert tree.side_for(5, "R") is None


@pytest.mark.parametrize("fill, expected", [(None, 1), (0.1, 1), (0.9, 2)])
def test_interval(fill, expected):
    assert interval_for(fill, 1, 2) == expected
