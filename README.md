# pytest-overlay

Load selected Python modules from a checkout while the rest of a package comes
from an installed wheel. This helps test Python changes in projects whose CUDA
or C++ extensions are expensive to build locally.

## Install

```sh
pip install pytest-overlay
```

Python 3.10 or later and pytest 7 or later are required. The plugin registers
automatically through pytest's plugin entry point.

## Use with pytest

```sh
pytest --overlay-root /path/to/checkout/src \
  --overlay-module mypackage.parsers \
  --overlay-module mypackage.utils
```

The root is the directory containing the top-level Python package. Use the
checkout directory itself for a flat layout, or its `src` or `python` directory
when that is where packages live. Each module selection includes its descendants.
Other modules continue to use the installed wheel.

Environment variables provide defaults:

```sh
export PYTEST_OVERLAY_ROOT=/path/to/checkout/src
export PYTEST_OVERLAY_MODULES=mypackage.parsers,mypackage.utils
pytest
```

Command-line values take precedence over the corresponding environment variable.
An explicit `--overlay-module` list replaces the environment list. The session
header shows the selected modules and their checkout paths. Installation happens
before pytest imports initial `conftest.py` files. When plugin autoloading is
disabled, load it explicitly with `-p pytest_overlay.plugin`.

## Use in scripts

```python
from pytest_overlay import install

overlay = install("/path/to/checkout/src", ["mypackage.parsers"])
import mypackage.parsers

print(mypackage.parsers.__file__)
overlay.uninstall()
```

Call `install` before importing selected modules. It rejects modules that are
already loaded. Removing the finder leaves previously imported modules in
`sys.modules`. Restart the Python process to return to a clean import state.
Regular packages, individual `.py` modules and namespace packages are supported.

## Background and limits

This approach was used to test TensorRT-LLM Python parser changes with an existing
binary wheel. See [TensorRT-LLM PR 20956](https://github.com/NVIDIA/TensorRT-LLM/pull/20956).
The developer must check that checkout Python APIs match the installed extensions.
The overlay changes Python import resolution and requires a trusted checkout.

## Development

```sh
pip install -e . pytest
python -m pytest -q
pytest-overlay --version
```

MIT license. Copyright (c) 2026 Leizhen Zhang.
