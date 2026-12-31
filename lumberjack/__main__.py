"""Command line entry point: ``python -m lumberjack [classic|turbo]``."""
import argparse

from . import __version__


def build_parser():
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--monitor", type=int, default=1, help="monitor number")

    parser = argparse.ArgumentParser(
        prog="lumberjack", description="Auto-player for Telegram LumberJack.")
    parser.add_argument("--version", action="version", version=__version__)
    modes = parser.add_subparsers(dest="mode", required=True)

    classic = modes.add_parser("classic", parents=[common], help="stable mode")
    classic.add_argument("--target", type=int, default=100, help="number of taps")
    classic.add_argument("--speed", type=int, default=30000,
                         help="extra pause per tap, microseconds")
    classic.add_argument("--stable", type=float, default=35,
                         help="how long the picture must be still, ms")

    turbo = modes.add_parser("turbo", parents=[common], help="experimental mode")
    turbo.add_argument("--target", type=int, default=1000, help="number of taps")
    turbo.add_argument("--fast", type=float, default=55,
                       help="tap interval when time is low, ms")
    turbo.add_argument("--slow", type=float, default=85,
                       help="tap interval when time is high, ms")
    turbo.add_argument("--lag", type=float, default=150,
                       help="maximum display delay, ms")
    return parser


def main(argv=None):
    args = vars(build_parser().parse_args(argv))
    mode = args.pop("mode")
    if mode == "classic":
        from .classic import run
    else:
        from .turbo import run
    run(**args)


if __name__ == "__main__":
    main()
