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
