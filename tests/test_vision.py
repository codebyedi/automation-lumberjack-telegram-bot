from lumberjack.vision import find_branches, find_buttons, time_left, tree_box

from .synthetic import FakeGame


def crop(img, box):
    left, top, width, height = box
    return img[top:top + height, left:left + width]


def test_finds_game_and_branches():
    img = FakeGame(seed=1).frame()
    buttons = find_buttons(img)
    assert buttons is not None
    box = tree_box(buttons)
    assert all(abs(a - b) <= 2 for a, b in zip(box, (164, 117, 400, 260)))
    assert find_branches(crop(img, box))


def test_reads_time_bar():
    img = FakeGame().frame()
    assert 0.5 < time_left(crop(img, (164, 117, 400, 260))) < 1.0


def test_no_game_on_blank_screen():
    game = FakeGame()
    game.dead = True
    assert find_buttons(game.frame()) is None
