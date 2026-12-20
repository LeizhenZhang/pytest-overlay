"""Test checkout Python modules with an installed binary wheel."""

__version__ = "0.1.0"

from .finder import install

__all__ = ["install", "__version__"]
