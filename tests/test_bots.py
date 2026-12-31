"""Runs both modes end to end against the synthetic game."""
import sys
import types

import pytest

from lumberjack import classic, turbo

from .synthetic import FakeGame


@pytest.fixture
def game(monkeypatch):
    game = FakeGame(seed=3, delay=0.03)

    class Capture:
        monitors = [None, {"left": 0, "top": 0, "width": 1280, "height": 720}]

        def grab(self, m):
            frame = game.frame()
            return frame[m["top"]:m["top"] + m["height"],
                         m["left"]:m["left"] + m["width"]]

    class Listener:
        def __init__(self, **kwargs):
            pass

        def start(self):
            pass

    keyboard = types.SimpleNamespace(
        Listener=Listener, Key=types.SimpleNamespace(esc=1))
    monkeypatch.setitem(sys.modules, "mss", types.SimpleNamespace(mss=Capture))
    monkeypatch.setitem(sys.modules, "pyautogui",
                        types.SimpleNamespace(click=game.click))
    monkeypatch.setitem(sys.modules, "pynput",
                        types.SimpleNamespace(keyboard=keyboard))
    return game


@pytest.mark.parametrize("bot, options", [
    (classic, {"speed": 0, "stable": 20}),
    (turbo, {}),
])
def test_survives(game, bot, options):
    bot.run(target=60, **options)
    assert not game.dead
    assert game.taps == 60
