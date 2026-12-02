
import pytest

from app.services.parser import (
    parse_srt_timestamp_line, 
    parse_srt, 
    parse_vtt,
    parse_transcript
)
from app.models.transcript import TranscriptEntry
from app.models.segment import TranscriptSegment


def test_parse_srt_timestamp_line():
    start_ms, end_ms = parse_srt_timestamp_line(
        "00:00:05,000 --> 00:00:12,500"
    )

    assert start_ms == 5000
    assert end_ms == 12500


def test_invalid_srt_timestamp_line():
    with pytest.raises(ValueError, match="Invalid SRT timestamp format"):
        parse_srt_timestamp_line("Invalid timestamp")

def test_parse_srt_file():
    entries = parse_srt("data/samples/python_lesson.srt")

    assert len(entries) == 3

    assert entries[0].start_ms == 5000
    assert entries[0].end_ms == 12500

    assert entries[0].text == "Welcome to today's lesson on Python."


def test_parse_multiline_subtitle():
    entries = parse_srt("data/samples/python_lesson.srt")

    assert entries[2].text == (
        "Variables allow us to store information. "
        "They are an important programming concept."
    )


def test_parse_srt_returns_transcript_entries():
    entries = parse_srt("data/samples/python_lesson.srt")

    assert isinstance(entries[0], TranscriptEntry)

def test_parse_empty_srt_file(tmp_path):
    file_path = tmp_path / "empty.srt"
    file_path.write_text("", encoding="utf-8")

    entries = parse_srt(str(file_path))

    assert entries == []

def test_parse_srt_with_missing_file():
    with pytest.raises(FileNotFoundError):
        parse_srt("data/samples/missing.srt")

def test_parse_srt_with_no_subtitle_text(tmp_path):
    file_path = tmp_path / "empty_caption.srt"

    file_path.write_text(
        "1\n"
        "00:00:05,000 --> 00:00:12,500\n",
        encoding="utf-8"
    )

    with pytest.raises(ValueError):
        parse_srt(str(file_path))

def test_parse_srt_with_invalid_timestamp(tmp_path):
    file_path = tmp_path / "invalid.srt"

    file_path.write_text(
        "1\n"
        "00:00:05,000 --> INVALID\n"
        "This is a caption.\n",
        encoding="utf-8"
    )

    with pytest.raises(ValueError):
        parse_srt(str(file_path))


def test_parse_srt_with_end_before_start(tmp_path):
    file_path = tmp_path / "wrong_order.srt"

    file_path.write_text(
        "1\n"
        "00:00:12,000 --> 00:00:05,000\n"
        "This is a caption.\n",
        encoding="utf-8"
    )

    with pytest.raises(ValueError):
        parse_srt(str(file_path))


def test_parse_srt_with_missing_caption_text(tmp_path):
    file_path = tmp_path / "missing_text.srt"

    file_path.write_text(
        "1\n"
        "00:00:05,000 --> 00:00:12,000\n",
        encoding="utf-8"
    )

    with pytest.raises(ValueError):
        parse_srt(str(file_path))

def test_parse_vtt_file():
    entries = parse_vtt("data/samples/python_lesson.vtt")

    assert len(entries) == 3
    assert entries[0].start_ms == 5000
    assert entries[0].end_ms == 12500
    assert entries[0].text == "Welcome to today's lesson on Python."

def test_parse_vtt_multiline_caption():
    entries = parse_vtt("data/samples/python_lesson.vtt")

    assert entries[2].text == (
        "Variables allow us to store information. "
        "They are an important programming concept."
    )

def test_parse_vtt_with_cue_identifier(tmp_path):
    file_path = tmp_path / "identifier.vtt"

    file_path.write_text(
        "WEBVTT\n\n"
        "intro\n"
        "00:05.000 --> 00:12.500\n"
        "Welcome to LessonLens.\n",
        encoding="utf-8"
    )

    entries = parse_vtt(str(file_path))

    assert len(entries) == 1
    assert entries[0].text == "Welcome to LessonLens."

def test_parse_vtt_ignores_note_blocks(tmp_path):
    file_path = tmp_path / "notes.vtt"

    file_path.write_text(
        "WEBVTT\n\n"
        "NOTE\n"
        "This is a comment.\n"
        "It should not appear in the transcript.\n\n"
        "00:00:05.000 --> 00:00:12.500\n"
        "Welcome to LessonLens.\n",
        encoding="utf-8"
    )

    entries = parse_vtt(str(file_path))

    assert len(entries) == 1
    assert entries[0].text == "Welcome to LessonLens."

def test_parse_vtt_ignores_note_between_cues(tmp_path):
    file_path = tmp_path / "notes_between.vtt"

    file_path.write_text(
        "WEBVTT\n\n"
        "00:00:01.000 --> 00:00:03.000\n"
        "First caption.\n\n"
        "NOTE\n"
        "This comment should be ignored.\n\n"
        "00:00:04.000 --> 00:00:06.000\n"
        "Second caption.\n",
        encoding="utf-8"
    )

    entries = parse_vtt(str(file_path))

    assert len(entries) == 2
    assert entries[0].text == "First caption."
    assert entries[1].text == "Second caption."

def test_parse_transcript_srt():

    entries = parse_transcript(
        "data/samples/python_lesson.srt", 
        "srt"
    )

    assert entries 
    assert all(
        isinstance(entry, TranscriptEntry) 
        for entry in entries
    )

def test_parse_transcript_vtt():

    entries = parse_transcript(
        "data/samples/python_lesson.vtt",
        "vtt"
    )

    assert entries
    assert all(
        isinstance(entry, TranscriptEntry)
        for entry in entries
    )

def test_parse_transcript_unsupported_format():
    with pytest.raises(ValueError):
        parse_transcript(
            "data/samples/python_lesson.txt",
            "txt"
        )

def test_segment_negative_start_time():
    with pytest.raises(ValueError):
        TranscriptSegment(
            start_ms=-1000,
            end_ms=30000,
            text="Introduction to Python"
        )

def test_segment_end_before_start():
    with pytest.raises(ValueError):
        TranscriptSegment(
            start_ms=30000,
            end_ms=10000,
            text="Introduction to Python"
        )

def test_segment_empty_text():
    with pytest.raises(ValueError):
        TranscriptSegment(
            start_ms=0,
            end_ms=30000,
            text=""
        )