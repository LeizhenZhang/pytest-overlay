"""Redirect selected import trees to a checkout."""

import importlib.abc
import importlib.machinery
import importlib.util
import sys
from pathlib import Path


class OverlayFinder(importlib.abc.MetaPathFinder):
    def __init__(self, root, modules):
        self.root = Path(root).resolve()
        self.modules = tuple(dict.fromkeys(modules))
        if not self.root.is_dir():
            raise ValueError(f"Overlay root is not a directory: {self.root}")
        if not self.modules:
            raise ValueError("At least one overlay module is required")
        for name in self.modules:
            if not name or not all(part.isidentifier() for part in name.split(".")):
                raise ValueError(f"Invalid module name: {name!r}")
            if self.source(name) is None:
                raise ValueError(f"Module {name} was not found under {self.root}")

    def matches(self, name):
        return any(name == m or name.startswith(m + ".") for m in self.modules)

    def source(self, name):
        base = self.root.joinpath(*name.split("."))
        if (base / "__init__.py").is_file():
            return base / "__init__.py"
        if base.with_suffix(".py").is_file():
            return base.with_suffix(".py")
        if base.is_dir():
            return base
        return None

    def find_spec(self, fullname, path=None, target=None):
        if not self.matches(fullname):
            return None
        source = self.source(fullname)
        if source is None:
            return None
        if source.is_dir():
            spec = importlib.machinery.ModuleSpec(fullname, loader=None, is_package=True)
            spec.submodule_search_locations = [str(source)]
            return spec
        locations = [str(source.parent)] if source.name == "__init__.py" else None
        return importlib.util.spec_from_file_location(
            fullname, source, submodule_search_locations=locations
        )

    def uninstall(self):
        """Remove this finder. Already imported modules remain in sys.modules."""
        if self in sys.meta_path:
            sys.meta_path.remove(self)


def install(root, modules):
    """Install an overlay before importing its modules and return its finder.

    Pass the directory containing the top-level package, e.g. a checkout's src.
    Selected modules that are already imported are rejected to avoid mixed state.
    """
    if isinstance(modules, str):
        modules = [m.strip() for m in modules.split(",") if m.strip()]
    finder = OverlayFinder(root, modules)
    loaded = sorted(name for name in sys.modules if finder.matches(name))
    if loaded:
        raise ValueError("Overlay modules are already imported: " + ", ".join(loaded))
    sys.meta_path.insert(0, finder)
    return finder
