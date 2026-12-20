# API and CLI reference

The import package is `pytest_overlay`. The following interfaces are taken from the current source declarations. See the [user guide](guide.md) for input contracts, outcome semantics and operational limits.

## Package exports

```python
from pytest_overlay import install, __version__
```

## `install`

```python
install(root, modules)
```

Install an overlay before importing its modules and return its finder.

Pass the directory containing the top-level package, e.g. a checkout's src.
Selected modules that are already imported are rejected to avoid mixed state.

[Implementation source](https://github.com/LeizhenZhang/pytest-overlay/blob/main/src/pytest_overlay/finder.py)

## Command entry points

| Command | Entry point |
|---|---|
| `pytest-overlay` | `pytest_overlay.cli:main` |

Run each command with `--help` for the installed version's argument list. The [guide](guide.md) contains complete invocation examples.

## Implementation modules

- [`pytest_overlay.__init__`](https://github.com/LeizhenZhang/pytest-overlay/blob/main/src/pytest_overlay/__init__.py)
- [`pytest_overlay.cli`](https://github.com/LeizhenZhang/pytest-overlay/blob/main/src/pytest_overlay/cli.py)
- [`pytest_overlay.finder`](https://github.com/LeizhenZhang/pytest-overlay/blob/main/src/pytest_overlay/finder.py)
- [`pytest_overlay.plugin`](https://github.com/LeizhenZhang/pytest-overlay/blob/main/src/pytest_overlay/plugin.py)
