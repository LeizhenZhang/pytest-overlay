import importlib
import sys

import pytest

from pytest_overlay import install

pytest_plugins = ["pytester"]


@pytest.fixture
def trees(tmp_path):
    wheel = tmp_path / "wheel"
    checkout = tmp_path / "checkout"
    for root, value in [(wheel, "wheel"), (checkout, "checkout")]:
        package = root / "fakepkg" / "sub"
        package.mkdir(parents=True)
        (package.parent / "__init__.py").write_text('origin = "wheel"\n')
        (package / "__init__.py").write_text(f'origin = "{value}"\n')
        (package / "x.py").write_text(f'origin = "{value}"\n')
        (package.parent / "single.py").write_text(f'origin = "{value}"\n')
    return wheel, checkout


@pytest.mark.parametrize("enabled", [True, False])
def test_pytest_before_conftest(pytester, trees, enabled):
    wheel, checkout = trees
    pytester.makeconftest(f'''
import sys
sys.path.insert(0, {str(wheel)!r})
import fakepkg.sub
assert fakepkg.sub.origin == {('checkout' if enabled else 'wheel')!r}
''')
    pytester.makepyfile('''
import fakepkg
import fakepkg.sub.x
def test_sources():
    assert fakepkg.origin == "wheel"
    assert fakepkg.sub.x.origin == fakepkg.sub.origin
''')
    args = ["-v"]
    if enabled:
        args += ["--overlay-root", str(checkout), "--overlay-module", "fakepkg.sub"]
    result = pytester.runpytest_subprocess(*args)
    result.assert_outcomes(passed=1)
    if enabled:
        result.stdout.fnmatch_lines([f"*overlay fakepkg.sub -> *{checkout.name}*__init__.py*"])


def test_environment_and_cli_precedence(pytester, trees, monkeypatch):
    wheel, checkout = trees
    monkeypatch.setenv("PYTEST_OVERLAY_ROOT", str(checkout))
    monkeypatch.setenv("PYTEST_OVERLAY_MODULES", "fakepkg.sub")
    pytester.makeconftest(f'import sys\nsys.path.insert(0, {str(wheel)!r})')
    pytester.makepyfile('''
import fakepkg.sub
def test_sources():
    assert fakepkg.sub.origin == "checkout"
''')
    pytester.runpytest_subprocess("-q").assert_outcomes(passed=1)
    pytester.makepyfile('''
import fakepkg.sub
import fakepkg.single
def test_sources():
    assert fakepkg.sub.origin == "wheel"
    assert fakepkg.single.origin == "checkout"
''')
    pytester.runpytest_subprocess("-q", "--overlay-module", "fakepkg.single").assert_outcomes(passed=1)


def test_script_api_and_already_loaded(trees, monkeypatch):
    wheel, checkout = trees
    monkeypatch.syspath_prepend(str(wheel))
    finder = install(checkout, ["fakepkg.sub"])
    try:
        assert importlib.import_module("fakepkg.sub.x").origin == "checkout"
        with pytest.raises(ValueError, match="already imported"):
            install(checkout, ["fakepkg.sub"])
    finally:
        finder.uninstall()
        for name in list(sys.modules):
            if name == "fakepkg" or name.startswith("fakepkg."):
                del sys.modules[name]


def test_invalid_configuration(pytester):
    result = pytester.runpytest_subprocess("--overlay-module", "fakepkg.sub")
    assert result.ret == pytest.ExitCode.USAGE_ERROR


def test_namespace_package(tmp_path, monkeypatch):
    namespace = tmp_path / "overlay_namespace"
    namespace.mkdir()
    (namespace / "part.py").write_text('value = 42\n')
    finder = install(tmp_path, ["overlay_namespace"])
    try:
        assert importlib.import_module("overlay_namespace.part").value == 42
    finally:
        finder.uninstall()
        for name in list(sys.modules):
            if name.startswith("overlay_namespace"):
                del sys.modules[name]
