import argparse

from . import __version__


def main(argv=None):
    parser = argparse.ArgumentParser(description="Run pytest with --overlay-root and --overlay-module")
    parser.add_argument("--version", action="version", version=f"pytest-overlay {__version__}")
    parser.parse_args(argv)
    parser.print_help()
    return 0
