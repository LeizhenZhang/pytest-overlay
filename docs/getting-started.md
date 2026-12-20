# Getting started

## Install

```sh
python -m pip install pytest-overlay==0.1.0
```

Python >=3.10 is declared by the package metadata. See [validation](validation.md) for the interpreters and integrations actually tested.

## Run the first example

```sh
pytest --overlay-root /path/to/checkout/src \
  --overlay-module mypackage.parsers
```

Replace the checkout path and module name with your trusted project. The root contains the top-level package.

## Continue

Read the [user guide](guide.md) for the full behavior contract and the [troubleshooting guide](troubleshooting.md) for incomplete or failed outcomes.
