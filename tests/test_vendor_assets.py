from __future__ import annotations

import importlib.util
from pathlib import Path

PROJECT = Path(__file__).parents[1]
SCRIPT = PROJECT / "scripts" / "validate_vendor_assets.py"
SPEC = importlib.util.spec_from_file_location("validate_vendor_assets", SCRIPT)
assert SPEC and SPEC.loader
validation = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(validation)


def test_vendored_assets_match_the_tracked_origin_manifest() -> None:
    validation.validate_vendor_assets()
