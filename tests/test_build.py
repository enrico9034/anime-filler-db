import json
from pathlib import Path

import pytest

from scripts.build import load_anime


@pytest.fixture
def naruto_entry():
    return {
        "kitsu_id": "11469",
        "mal_id": 20,
        "anidb_id": 239,
        "anilist_id": 20,
        "title": "Naruto",
        "title_english": "Naruto",
        "total_episodes": 220,
        "episodes": {"1": {"category": "manga_canon", "is_filler": False, "title": "Enter Naruto"}},
        "sources": [{"name": "animefillerlist", "url": "https://...", "scraped_at": "2026-05-07T00:00:00Z"}],
        "schema_version": 1,
        "last_updated": "2026-05-07T00:00:00Z",
    }


def write_anime(path: Path, entry: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(entry))


def test_load_anime_empty(tmp_path):
    (tmp_path / "data").mkdir()
    assert load_anime(tmp_path / "data") == []


def test_load_anime_single(tmp_path, naruto_entry):
    write_anime(tmp_path / "data" / "11469.json", naruto_entry)
    assert load_anime(tmp_path / "data") == [naruto_entry]


def test_load_anime_sorted_by_kitsu_id(tmp_path, naruto_entry):
    a = {**naruto_entry, "kitsu_id": "100"}
    b = {**naruto_entry, "kitsu_id": "50"}
    write_anime(tmp_path / "data" / "100.json", a)
    write_anime(tmp_path / "data" / "50.json", b)
    result = load_anime(tmp_path / "data")
    assert [e["kitsu_id"] for e in result] == ["50", "100"]


from scripts.build import build_all_json


def test_build_all_json_shape(naruto_entry):
    result = build_all_json([naruto_entry], "2026-05-10T03:14:22Z")
    assert result == {
        "schema_version": 1,
        "generated_at": "2026-05-10T03:14:22Z",
        "anime": [naruto_entry],
    }


from scripts.build import build_index


def test_build_index_by_kitsu(naruto_entry):
    assert build_index([naruto_entry], "kitsu_id") == {"11469": naruto_entry}


def test_build_index_by_mal(naruto_entry):
    assert build_index([naruto_entry], "mal_id") == {"20": naruto_entry}


def test_build_index_skips_entries_without_field(naruto_entry):
    no_mal = {**naruto_entry, "kitsu_id": "999"}
    del no_mal["mal_id"]
    result = build_index([naruto_entry, no_mal], "mal_id")
    assert "20" in result
    assert "999" not in result


from scripts.build import build


def test_build_writes_all_outputs(tmp_path, naruto_entry):
    write_anime(tmp_path / "data" / "11469.json", naruto_entry)
    (tmp_path / "unmatched.json").write_text(
        '{"schema_version":1,"last_updated":"2026-05-07T00:00:00Z","entries":[]}'
    )

    output = tmp_path / "out"
    build(tmp_path, output, generated_at="2026-05-10T03:14:22Z")

    assert (output / "all.json").exists()
    assert (output / "index-by-kitsu.json").exists()
    assert (output / "index-by-mal.json").exists()
    assert (output / "index-by-anidb.json").exists()
    assert (output / "index-by-anilist.json").exists()
    assert (output / "data" / "11469.json").exists()
    assert (output / "unmatched.json").exists()


def test_build_all_json_content(tmp_path, naruto_entry):
    write_anime(tmp_path / "data" / "11469.json", naruto_entry)
    output = tmp_path / "out"
    build(tmp_path, output, generated_at="2026-05-10T03:14:22Z")
    content = json.loads((output / "all.json").read_text())
    assert content["schema_version"] == 1
    assert content["generated_at"] == "2026-05-10T03:14:22Z"
    assert content["anime"] == [naruto_entry]


def test_build_uses_current_time_when_not_specified(tmp_path, naruto_entry):
    write_anime(tmp_path / "data" / "11469.json", naruto_entry)
    output = tmp_path / "out"
    build(tmp_path, output)
    content = json.loads((output / "all.json").read_text())
    assert content["generated_at"].endswith("Z")
    assert "T" in content["generated_at"]
