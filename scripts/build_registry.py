#!/usr/bin/env python3
"""Validate package files and generate the public registry.json."""

import json
import re
import sys
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACKAGES_DIR = ROOT / "packages"
OUTPUT = ROOT / "registry.json"
ALLOWED_SOURCES = {"github", "gitlab", "tangled", "gitcafe"}
NAME_RE = re.compile(r"^[a-z0-9][a-z0-9-]*$")


def validate_package(path: Path, data: dict) -> list[str]:
    errors = []
    if not isinstance(data, dict):
        return [f"{path}: top-level value must be an object"]

    package_id = data.get("id")
    try:
        uuid.UUID(package_id)
    except (TypeError, ValueError):
        errors.append(f"{path}: invalid UUID id")

    name = data.get("name")
    if not isinstance(name, str) or not NAME_RE.fullmatch(name):
        errors.append(f"{path}: invalid name")

    source = data.get("source")
    if source not in ALLOWED_SOURCES:
        errors.append(f"{path}: unsupported source")

    repo = data.get("repo")
    if not isinstance(repo, str) or not re.fullmatch(r"[^\s/]+/[^\s]+", repo):
        errors.append(f"{path}: invalid repo")
    elif source in {"github", "tangled", "gitcafe"} and repo.count("/") != 1:
        errors.append(f"{path}: {source} repo must be owner/repo")

    if "description" in data and not isinstance(data["description"], str):
        errors.append(f"{path}: description must be a string")

    version = data.get("version")
    if not isinstance(version, str) or not version or any(ch.isspace() for ch in version):
        errors.append(f"{path}: version must be a non-empty string without whitespace")

    kind = data.get("kind", "")
    if kind not in {"", "cli", "desktop"}:
        errors.append(f"{path}: kind must be cli or desktop")

    for field in ("executable", "asset_linux", "asset_windows", "asset_macos"):
        value = data.get(field)
        if value is not None and (not isinstance(value, str) or any(ch.isspace() for ch in value)):
            errors.append(f"{path}: {field} must be a string without whitespace")

    aliases = data.get("aliases", [])
    if not isinstance(aliases, list):
        errors.append(f"{path}: aliases must be a list")
    else:
        seen_aliases = set()
        for alias in aliases:
            if not isinstance(alias, str) or not NAME_RE.fullmatch(alias):
                errors.append(f"{path}: invalid alias")
            elif alias == name:
                errors.append(f"{path}: alias must differ from package name")
            elif alias in seen_aliases:
                errors.append(f"{path}: duplicate alias '{alias}'")
            else:
                seen_aliases.add(alias)

    return errors


def collect_packages(validate_only: bool) -> int:
    if not PACKAGES_DIR.is_dir():
        print("packages/ directory is missing", file=sys.stderr)
        return 1

    packages = []
    errors = []
    seen_ids = set()
    seen_names = set()

    for path in sorted(PACKAGES_DIR.glob("*.json")):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as error:
            errors.append(f"{path}: {error}")
            continue
        errors.extend(validate_package(path, data))
        if not isinstance(data, dict):
            continue
        package_id = data.get("id")
        name = data.get("name")
        if package_id in seen_ids:
            errors.append(f"{path}: duplicate id {package_id}")
        else:
            seen_ids.add(package_id)
        if name in seen_names:
            errors.append(f"{path}: duplicate name {name}")
        else:
            seen_names.add(name)
        if path.stem != package_id:
            errors.append(f"{path}: filename must be <uuid>.json")
        package = {
            "id": data.get("id"),
            "name": data.get("name"),
            "source": data.get("source"),
            "repo": data.get("repo"),
            "description": data.get("description", ""),
            "version": data.get("version", ""),
        }
        for field in ("kind", "executable", "asset_linux", "asset_windows", "asset_macos"):
            if data.get(field):
                package[field] = data[field]
        if data.get("aliases"):
            package["aliases"] = data["aliases"]
        packages.append(package)

    alias_owners: dict[str, str] = {}
    for package in packages:
        for alias in package.get("aliases", []):
            if alias in seen_names:
                errors.append(f"alias '{alias}' collides with a package name")
            if alias in alias_owners:
                errors.append(
                    f"alias '{alias}' is shared by '{alias_owners[alias]}' and '{package['name']}'"
                )
            else:
                alias_owners[alias] = package["name"]

    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        return 1

    packages.sort(key=lambda package: package["name"])
    generated = {"schema": 1, "packages": packages}
    encoded = json.dumps(generated, indent=2) + "\n"

    if validate_only:
        print(f"validated {len(packages)} package(s)")
        return 0

    OUTPUT.write_text(encoded, encoding="utf-8")
    print(f"wrote {OUTPUT} with {len(packages)} package(s)")
    return 0


if __name__ == "__main__":
    sys.exit(collect_packages("--validate-only" in sys.argv))
