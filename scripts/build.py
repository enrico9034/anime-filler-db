"""Build aggregated bundles for GitHub Pages from per-anime JSON files."""
import argparse
import json
import shutil
from datetime import datetime, timezone
from pathlib import Path

SCHEMA_VERSION = 1


def load_anime(data_dir: Path) -> list[dict]:
    entries = []
    for path in sorted(data_dir.glob("*.json")):
        with path.open() as f:
            entries.append(json.load(f))
    entries.sort(key=lambda e: int(e["kitsu_id"]))
    return entries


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


def write_json(path: Path, payload: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w") as f:
        json.dump(payload, f, separators=(",", ":"))


def _utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def build(source_dir: Path, output_dir: Path, generated_at: str | None = None) -> None:
    if generated_at is None:
        generated_at = _utc_now_iso()

    entries = load_anime(source_dir / "data")
    output_dir.mkdir(parents=True, exist_ok=True)

    write_json(output_dir / "all.json", build_all_json(entries, generated_at))
    for id_field, file_name in [
        ("kitsu_id", "index-by-kitsu.json"),
        ("mal_id", "index-by-mal.json"),
        ("anidb_id", "index-by-anidb.json"),
        ("anilist_id", "index-by-anilist.json"),
    ]:
        write_json(output_dir / file_name, build_index(entries, id_field))

    if (source_dir / "data").exists():
        shutil.copytree(source_dir / "data", output_dir / "data", dirs_exist_ok=True)
    if (source_dir / "unmatched.json").exists():
        shutil.copy(source_dir / "unmatched.json", output_dir / "unmatched.json")


def main() -> None:
    parser = argparse.ArgumentParser(description="Build anime-filler-db Pages bundles.")
    parser.add_argument("output_dir", type=Path, help="Output directory for built bundles.")
    parser.add_argument(
        "--source-dir", type=Path, default=Path("."),
        help="Source repo root (default: current directory).",
    )
    args = parser.parse_args()
    build(args.source_dir, args.output_dir)


if __name__ == "__main__":
    main()
