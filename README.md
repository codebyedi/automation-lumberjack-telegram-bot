<p align="center">
  <img src="assets/banner.png" alt="LumberJack Telegram Bot" width="100%">
</p>

# LumberJack Telegram Bot

[![tests](https://github.com/CodeByEdi/automation-lumberjack-telegram-bot/actions/workflows/tests.yml/badge.svg)](https://github.com/CodeByEdi/automation-lumberjack-telegram-bot/actions/workflows/tests.yml)
![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)

A computer-vision bot that plays the Telegram **LumberJack** game (`@gamebot`)
by watching the screen and clicking the arrow buttons. It does not touch the
game's code or network traffic.

[فارسی](README.fa.md)

## Features

- Finds the game on screen automatically, at any window size
- Detects branches by colour and picks the safe side
- **Classic mode:** verifies every tap before the next one
- **Turbo mode (experimental):** remembers upcoming branches and adapts its speed to the time bar
- Emergency stop with `ESC`


<!-- ================= VIDEO SHOWCASE ================= -->

<h2 align="center">🎬 Project Showcase</h2>

<p align="center">
  <b>See the automation in action.</b><br>
  Watch how computer vision detects branches and controls the game automatically.
</p>

<table align="center" width="100%">
<tr>
<td align="center" bgcolor="#240D12">

<br>

<img src="assets/logo.png" width="90" alt="CodeByEdi Logo">

<h1>
  <font color="#FF3344">🪓 LUMBERJACK BOT</font>
</h1>

<p>
  <b>CODEBYEDI</b> · PROJECT DEMONSTRATION
</p>

<img src="https://img.shields.io/badge/PROJECT-DEMO-FF3344?style=for-the-badge&logo=youtube&logoColor=white" />

<br><br>

<a href="https://www.youtube.com/watch?v=YOUR_VIDEO_ID">
  <img
    src="https://img.youtube.com/vi/YOUR_VIDEO_ID/maxresdefault.jpg"
    width="85%"
    alt="Watch LumberJack Bot Demo"
  />
</a>

<br><br>

<a href="https://www.youtube.com/watch?v=YOUR_VIDEO_ID">
  <img src="https://img.shields.io/badge/▶_WATCH_FULL_DEMO-FF0033?style=for-the-badge&logo=youtube&logoColor=white" />
</a>

<br><br>

<sub>
  COMPUTER VISION · SMART AUTOMATION · PYTHON
</sub>

<br><br>

</td>
</tr>
</table>

<p align="center">
  <sub>
    ✦ BUILT WITH PYTHON · POWERED BY OPENCV ✦
  </sub>
</p>

<!-- =============== END SHOWCASE =============== -->

## Requirements

- Windows 10/11 (the only platform it has been used on)
- Python 3.9 or newer
- Telegram Web with the game fully visible on screen

## Installation

```bash
git clone https://github.com/CodeByEdi/automation-lumberjack-telegram-bot.git
cd automation-lumberjack-telegram-bot
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Usage

1. Open the game in Telegram Web.
2. Start the bot.
3. Press **Play** and leave the mouse alone.

```bash
python -m lumberjack classic --target 500
python -m lumberjack turbo --target 1000
```

### Classic mode

| Option | Default | Meaning |
|---|---|---|
| `--target` | 100 | Number of taps |
| `--speed` | 30000 | Extra pause after each tap (microseconds) |
| `--stable` | 35 | How long the picture must be still (ms) |
| `--monitor` | 1 | Monitor number |

Faster preset: `--speed 0 --stable 20`

### Turbo mode

| Option | Default | Meaning |
|---|---|---|
| `--target` | 1000 | Number of taps |
| `--fast` | 55 | Tap interval when time is low (ms) |
| `--slow` | 85 | Tap interval when time is high (ms) |
| `--lag` | 150 | Maximum display delay (ms) |
| `--monitor` | 1 | Monitor number |

## Results

| Mode | Settings | Result |
|---|---|---|
| Classic | `--speed 0 --stable 20` | Score of 420 in live play, then ran out of time |
| Turbo | defaults | Tested in simulation only |

## Troubleshooting

| Problem | Try |
|---|---|
| Game not detected | Keep both arrow buttons uncovered; try `--monitor 2` |
| Hits a branch (classic) | Raise `--stable` and `--speed` |
| Hits a branch (turbo) | `--fast 70 --slow 100 --lag 220` |
| Runs out of time | Lower the intervals step by step |

## How it works

See [docs/how-it-works.md](docs/how-it-works.md).

## Development

```bash
pip install -r requirements-dev.txt
pytest
```

## Disclaimer

For learning computer vision and automation. Game scores are shown on chat
leaderboards, so use a private or test chat and follow Telegram's terms. This
project is not affiliated with Telegram or the game's authors.

## Author

**CodeByEdi** ([@CodeByEdi](https://github.com/CodeByEdi))

## License

[MIT](LICENSE)
