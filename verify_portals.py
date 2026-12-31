"""Validate data/portals.json schema, uniqueness, and official domain safety."""

from __future__ import annotations

import json
from pathlib import Path
from urllib.parse import urlparse

ALLOWED_CATEGORIES = {"exams", "jobs", "admissions", "dbt", "yojana", "documents"}
OFFICIAL_SUFFIXES = (".gov.in", ".nic.in", ".ac.in")
ALLOWLISTED_HOSTS = {
    "www.ibps.in",
    "sbi.co.in",
    "www.npci.org.in",
}
REQUIRED_FIELDS = ("id", "name", "name_hi", "category", "scope", "url", "description")


def is_official_host(host: str) -> bool:
    host = host.lower().strip()
    if host in ALLOWLISTED_HOSTS:
        return True
    return any(host.endswith(suffix) for suffix in OFFICIAL_SUFFIXES)


def validate_dataset(data: dict) -> list[str]:
    errors: list[str] = []
    if not isinstance(data, dict):
        return ["Root JSON must be an object."]

    portals = data.get("portals")
    if not isinstance(portals, list) or not portals:
        return ["`portals` must be a non-empty list."]

    seen_ids: set[str] = set()
    seen_urls: set[str] = set()

    for idx, entry in enumerate(portals):
        if not isinstance(entry, dict):
            errors.append(f"Entry #{idx} is not an object.")
            continue

        for field in REQUIRED_FIELDS:
            val = entry.get(field)
            if not isinstance(val, str) or not val.strip():
                errors.append(f"Entry #{idx} missing non-empty string `{field}`.")

        pid = entry.get("id", "")
        if pid in seen_ids:
            errors.append(f"Duplicate id: {pid}")
        seen_ids.add(pid)

        cat = entry.get("category", "")
        if cat not in ALLOWED_CATEGORIES:
            errors.append(f"Entry `{pid}` has invalid category `{cat}`.")

        url = entry.get("url", "")
        parsed = urlparse(url)
        if parsed.scheme != "https" or not parsed.netloc:
            errors.append(f"Entry `{pid}` must use valid https:// URL (got `{url}`).")
        elif not is_official_host(parsed.netloc):
            errors.append(f"Entry `{pid}` host `{parsed.netloc}` is not an official/allowlisted domain.")

        norm_url = url.rstrip("/").lower()
        if norm_url in seen_urls:
            errors.append(f"Duplicate URL: {url}")
        seen_urls.add(norm_url)

    return errors


def main() -> int:
    data_path = Path(__file__).parent / "data" / "portals.json"
    with data_path.open("r", encoding="utf-8") as fh:
        payload = json.load(fh)

    errors = validate_dataset(payload)
    if errors:
        print("VALIDATION FAILED:")
        for err in errors:
            print(f" - {err}")
        return 1

    print(f"OK: {len(payload['portals'])} verified official Indian portals passed all checks.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
