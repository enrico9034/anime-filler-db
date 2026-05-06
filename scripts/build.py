"""Build aggregated bundles for GitHub Pages from per-anime JSON files."""
import json
from pathlib import Path


def load_anime(data_dir: Path) -> list[dict]:
    entries = []
    for path in sorted(data_dir.glob("*.json")):
        with path.open() as f:
            entries.append(json.load(f))
    entries.sort(key=lambda e: int(e["kitsu_id"]))
    return entries


SCHEMA_VERSION = 1


def build_all_json(entries: list[dict], generated_at: str) -> dict:
    return {
        "schema_version": SCHEMA_VERSION,
        "generated_at": generated_at,
        "anime": entries,
    }


def build_index(entries: list[dict], id_field: str) -> dict:
    return {
        str(e[id_field]): e
        for e in entries
        if e.get(id_field) is not None
    }
