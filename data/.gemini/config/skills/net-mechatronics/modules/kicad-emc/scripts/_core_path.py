"""Resolve sibling kicad-review & electronics-bom-jlcpcb script dirs on sys.path."""
import sys
from pathlib import Path


def _find_modules_root() -> Path:
    cur = Path(__file__).resolve()
    for p in cur.parents:
        if (p / "kicad-review" / "scripts").is_dir():
            return p
    return cur.parents[2]


_MODS = _find_modules_root()
CORE_DIRS = (
    _MODS / "kicad-review" / "scripts",
    _MODS / "electronics-bom-jlcpcb" / "datasheets" / "scripts",
    _MODS / "electronics-bom-jlcpcb" / "datasheets",
    _MODS / "kicad" / "scripts",
    _MODS / "datasheets" / "scripts",
    _MODS / "datasheets",
)


def ensure_core_on_path() -> None:
    for d in reversed(CORE_DIRS):
        s = str(d)
        if d.is_dir() and s not in sys.path:
            sys.path.insert(0, s)


ensure_core_on_path()
