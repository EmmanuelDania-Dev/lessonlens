import json

import pytest

from app.models.segment import TranscriptSegment
from app.services.exporter import (
    export_segments_to_json,
    save_json_export,
    export_segments_to_csv,
    save_csv_export
)

@pytest.fixture
def sample_segments():
    return [
        TranscriptSegment(
            start_ms=0,
            end_ms=5000,
            text="Introduction to Python."
        ),
        TranscriptSegment(
            start_ms=5000,
            end_ms=10000,
            text="Understanding variables."
        )
    ]

def test_export_segments_to_json(sample_segments):
    result = export_segments_to_json(sample_segments)

    data = json.loads(result)

    assert len(data) == 2
    assert data[0]["text"] == "Introduction to Python."
    assert data[1]["start_ms"] == 5000

def test_save_json_export(sample_segments, tmp_path, monkeypatch):
    monkeypatch.setattr(
        "app.services.exporter.EXPORT_DIR",
        tmp_path
    )

    result = save_json_export(
        sample_segments,
        "lesson.json"
    )

    file_path = tmp_path / "lesson.json"

    assert file_path.exists()
    assert result == str(file_path)

    data = json.loads(file_path.read_text(encoding="utf-8"))

    assert len(data) == 2

def test_save_json_export_adds_extension(sample_segments, tmp_path, monkeypatch):
    monkeypatch.setattr(
        "app.services.exporter.EXPORT_DIR",
        tmp_path
    )

    save_json_export(sample_segments, "lesson")

    assert (tmp_path / "lesson.json").exists()

def test_save_json_export_rejects_empty_filename(sample_segments):
    with pytest.raises(ValueError, match="Filename cannot be empty."):
        save_json_export(sample_segments, "")

def test_save_json_export_rejects_directory_path(sample_segments):
    with pytest.raises(ValueError, match="directory paths"):
        save_json_export(sample_segments, "../lesson.json")

def test_export_segments_to_csv(sample_segments):
    result = export_segments_to_csv(sample_segments)

    lines = result.strip().splitlines()

    assert lines[0] == "start_ms,end_ms,text"
    assert len(lines) == 3
    assert "Introduction to Python." in lines[1]
    assert "Understanding variables." in lines[2]

def test_save_csv_export(sample_segments, tmp_path, monkeypatch):
    monkeypatch.setattr(
        "app.services.exporter.EXPORT_DIR",
        tmp_path
    )

    result = save_csv_export(
        sample_segments,
        "lesson.csv"
    )

    file_path = tmp_path / "lesson.csv"

    assert file_path.exists()
    assert result == str(file_path)

    content = file_path.read_text(encoding="utf-8")

    assert "start_ms,end_ms,text" in content
    assert "Introduction to Python." in content

def test_save_csv_export_adds_extension(
    sample_segments, tmp_path, monkeypatch
):
    monkeypatch.setattr(
        "app.services.exporter.EXPORT_DIR",
        tmp_path
    )

    save_csv_export(sample_segments, "lesson")

    assert (tmp_path / "lesson.csv").exists()

def test_save_csv_export_rejects_empty_filename(
    sample_segments
):
    with pytest.raises(
        ValueError,
        match="Filename cannot be empty"
    ):
        save_csv_export(sample_segments, "")

def test_save_csv_export_rejects_directory_path(
    sample_segments
):
    with pytest.raises(
        ValueError,
        match="directory paths"
    ):
        save_csv_export(sample_segments, "../lesson.csv")