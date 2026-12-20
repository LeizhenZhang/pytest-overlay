# pytest-overlay

<picture>
  <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/LeizhenZhang/pytest-overlay/main/docs/assets/banner-mobile.svg">
  <img src="https://raw.githubusercontent.com/LeizhenZhang/pytest-overlay/main/docs/assets/banner.svg" alt="pytest-overlay: Test Python changes with an existing binary wheel.">
</picture>

[![Documentation Status](https://github.com/LeizhenZhang/pytest-overlay/actions/workflows/docs.yml/badge.svg)](https://leizhenzhang.github.io/pytest-overlay/) [![Tests](https://github.com/LeizhenZhang/pytest-overlay/actions/workflows/test.yml/badge.svg)](https://github.com/LeizhenZhang/pytest-overlay/actions/workflows/test.yml) [![PyPI version](https://img.shields.io/pypi/v/pytest-overlay?color=475569)](https://pypi.org/project/pytest-overlay/) [![Python requirement](https://img.shields.io/badge/Python-%3E%3D3.10-3776AB?logo=python&logoColor=white)](https://github.com/LeizhenZhang/pytest-overlay/blob/main/pyproject.toml) [![License](https://img.shields.io/github/license/LeizhenZhang/pytest-overlay)](https://github.com/LeizhenZhang/pytest-overlay/blob/main/LICENSE)

[![Release History](https://img.shields.io/badge/%E2%9C%8D%EF%B8%8F_Release_History%21--None.svg?style=social&logo=github)](https://github.com/LeizhenZhang/pytest-overlay/releases) [![GitHub stars](https://img.shields.io/github/stars/LeizhenZhang/pytest-overlay?style=social)](https://github.com/LeizhenZhang/pytest-overlay/stargazers)

[Documentation](https://leizhenzhang.github.io/pytest-overlay/) · [Quick start](#quick-start) · [User guide](https://leizhenzhang.github.io/pytest-overlay/guide/) · [API reference](https://leizhenzhang.github.io/pytest-overlay/reference/) · [Examples](https://leizhenzhang.github.io/pytest-overlay/examples/) · [Release history](https://github.com/LeizhenZhang/pytest-overlay/releases)

Test checkout Python modules with an installed binary wheel.

## What it does

- Overlay selected modules from a trusted checkout.
- Keep the remaining package in its installed wheel.
- Inspect the active module paths during pytest.

## Install

```sh
python -m pip install pytest-overlay==0.1.0
```

Python >=3.10 is declared by the package metadata. See [validation](https://leizhenzhang.github.io/pytest-overlay/validation/) for the interpreters and integrations actually tested.

## Quick start

```sh
pytest --overlay-root /path/to/checkout/src \
  --overlay-module mypackage.parsers
```

Replace the checkout path and module name with your trusted project. The root contains the top-level package.

## How it works

<picture>
  <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/LeizhenZhang/pytest-overlay/main/docs/assets/workflow-mobile.svg">
  <img src="https://raw.githubusercontent.com/LeizhenZhang/pytest-overlay/main/docs/assets/workflow.svg" alt="pytest-overlay workflow">
</picture>

## Documentation

| Start here | What you will find |
|---|---|
| [Getting started](https://leizhenzhang.github.io/pytest-overlay/getting-started/) | Installation, first run and environment requirements |
| [User guide](https://leizhenzhang.github.io/pytest-overlay/guide/) | Project-specific behavior, options and supported inputs |
| [API and CLI reference](https://leizhenzhang.github.io/pytest-overlay/reference/) | Source-derived interfaces and command entry points |
| [Examples](https://leizhenzhang.github.io/pytest-overlay/examples/) | Runnable examples and configuration recipes |
| [Validation and limits](https://leizhenzhang.github.io/pytest-overlay/validation/) | Actual checks and compatibility boundaries |
| [Troubleshooting](https://leizhenzhang.github.io/pytest-overlay/troubleshooting/) | Common failure states and what to inspect |
| [Release history](https://github.com/LeizhenZhang/pytest-overlay/blob/main/CHANGELOG.md) | Published version history and unreleased changes |

## Release status

Current PyPI release: **0.1.0**. Install from PyPI with the command above.

Documentation follows the current `main` branch. Version-tagged source is available from [GitHub Releases](https://github.com/LeizhenZhang/pytest-overlay/releases).

## Contributing

See [CONTRIBUTING.md](https://github.com/LeizhenZhang/pytest-overlay/blob/main/CONTRIBUTING.md) for local checks, documentation builds and issue guidance.

## License

[MIT License](https://github.com/LeizhenZhang/pytest-overlay/blob/main/LICENSE). Copyright (c) 2026 Leizhen Zhang.
