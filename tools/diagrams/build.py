"""Rebuild every chapter's diagrams:  python3 tools/diagrams/build.py [chapter-module ...]"""
import importlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
ROOT = HERE.parent.parent
MODULES = ["introduction", "networking", "load_balancing", "databases", "caching", "messaging", "distributed", "reliability", "architecture", "observability", "security"]

for name in sys.argv[1:] or MODULES:
    mod = importlib.import_module(name)
    out = ROOT / mod.CHAPTER_DIR / "diagrams"
    mod.build(out)
    print(f"built {name} -> {out.relative_to(ROOT)}")
