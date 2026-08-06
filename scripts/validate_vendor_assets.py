"""Validate every vendored browser asset against its tracked origin manifest."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

PROJECT = Path(__file__).parents[1]
ASSET_ROOT = PROJECT / "src" / "satn" / "assets"
MANIFEST = ASSET_ROOT / "vendor-manifest.json"
SCHEMA_VERSION = "satn-vendored-assets/v1"
SHA256_LENGTH = 64


def validate_vendor_assets() -> None:
    payload = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if set(payload) != {"schema_version", "packages"}:
        raise ValueError("vendor manifest has unsupported fields")
    if payload["schema_version"] != SCHEMA_VERSION:
        raise ValueError(f"vendor manifest schema_version must be {SCHEMA_VERSION}")
    packages = payload["packages"]
    if not isinstance(packages, list) or not packages:
        raise ValueError("vendor manifest must contain at least one package")

    declared_assets: set[str] = set()
    for package in packages:
        required = {
            "name",
            "ecosystem",
            "version",
            "source",
            "license",
            "reviewed_on",
            "assets",
        }
        if not isinstance(package, dict) or set(package) != required:
            raise ValueError("vendored package entry has unsupported fields")
        if package["ecosystem"] != "npm" or not package["source"].startswith(
            "https://registry.npmjs.org/"
        ):
            raise ValueError("vendored npm package must identify its registry tarball")
        assets = package["assets"]
        if not isinstance(assets, dict) or not assets:
            raise ValueError("vendored package must identify its local assets")
        for relative_name, expected_sha256 in assets.items():
            if Path(relative_name).name != relative_name or relative_name in declared_assets:
                raise ValueError("vendored asset names must be unique direct-child paths")
            if (
                not isinstance(expected_sha256, str)
                or len(expected_sha256) != SHA256_LENGTH
                or any(character not in "0123456789abcdef" for character in expected_sha256)
            ):
                raise ValueError(f"vendored asset SHA-256 is invalid: {relative_name}")
            asset = ASSET_ROOT / relative_name
            if not asset.is_file() or asset.is_symlink():
                raise ValueError(f"vendored asset is missing or unsafe: {relative_name}")
            actual_sha256 = hashlib.sha256(asset.read_bytes()).hexdigest()
            if actual_sha256 != expected_sha256:
                raise ValueError(f"vendored asset checksum differs: {relative_name}")
            declared_assets.add(relative_name)

    maplibre_assets = {path.name for path in ASSET_ROOT.glob("maplibre-gl.*")}
    if not maplibre_assets <= declared_assets:
        raise ValueError("every vendored MapLibre asset must appear in the manifest")


if __name__ == "__main__":
    validate_vendor_assets()
    print(f"Validated vendored assets from {MANIFEST.relative_to(PROJECT)}")
