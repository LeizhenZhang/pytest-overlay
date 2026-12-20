"""Install overlays before initial conftest imports."""

import os

import pytest

from .finder import install


def pytest_addoption(parser):
    group = parser.getgroup("overlay")
    group.addoption("--overlay-root", help="Directory containing checkout packages")
    group.addoption("--overlay-module", action="append", default=None,
                    help="Module import tree to load from the checkout. Repeatable.")


def _install(config, options):
    if hasattr(config, "_checkout_overlay"):
        return
    root = options.overlay_root
    if root is None:
        root = os.environ.get("PYTEST_OVERLAY_ROOT")
    modules = options.overlay_module
    if modules is None:
        modules = [m.strip() for m in os.environ.get("PYTEST_OVERLAY_MODULES", "").split(",")
                   if m.strip()]
    if not root and not modules:
        return
    if not root or not modules:
        raise pytest.UsageError("Overlay requires both a root and at least one module")
    try:
        finder = install(root, modules)
    except ValueError as exc:
        raise pytest.UsageError(str(exc)) from exc
    config._checkout_overlay = finder
    config.add_cleanup(finder.uninstall)


@pytest.hookimpl(tryfirst=True)
def pytest_load_initial_conftests(early_config, parser, args):
    _install(early_config, parser.parse_known_args(args))


def pytest_configure(config):
    _install(config, config.option)


def pytest_report_header(config):
    finder = getattr(config, "_checkout_overlay", None)
    if finder is not None:
        return [f"overlay {name} -> {finder.source(name)}" for name in finder.modules]
