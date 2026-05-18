"""Import helper for baselines with conflicting module names.

When multiple baselines define modules with the same name (e.g. `models`,
`utils`), they cannot be imported simultaneously. This helper isolates
each baseline's imports by temporarily replacing sys.modules.

Usage:
    with isolated_imports("baselines/baseline_a"):
        from models import Encoder
        # baseline_a's Encoder
"""
import sys
from contextlib import contextmanager
from pathlib import Path


@contextmanager
def isolated_imports(baseline_path):
    """Context manager to import from a baseline with isolated sys.modules."""
    baseline_path = Path(baseline_path).resolve()
    saved_modules = {}
    saved_path = sys.path[:]

    # Prepend baseline path
    sys.path.insert(0, str(baseline_path))

    try:
        yield
    finally:
        # Restore sys.path
        sys.path[:] = saved_path
        # Clean up modules loaded from this baseline
        for mod_name in list(sys.modules.keys()):
            mod = sys.modules.get(mod_name)
            if mod is not None and hasattr(mod, "__file__") and mod.__file__:
                try:
                    if str(baseline_path) in str(Path(mod.__file__).resolve()):
                        del sys.modules[mod_name]
                except (ValueError, OSError):
                    pass
