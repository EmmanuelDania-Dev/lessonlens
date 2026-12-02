import pytest

from app.services.segmenter import segment_transcript
from app.models.transcript import TranscriptEntry


def test_segment_empty_entries():
    result = segment_transcript([])

    assert result == []

def test_segment_entries_within_duration():
    entries = [
        TranscriptEntry(
            start_ms=0,
            end_ms=10_000,
            text="Introduction to Python"
        ),
        TranscriptEntry(
            start_ms=10_000,
            end_ms=20_000,
            text="Understanding variables"
        )
    ]

    result = segment_transcript(entries)

    assert len(result) == 1
    assert result[0].start_ms == 0
    assert result[0].end_ms == 20_000
    assert result[0].text == "Introduction to Python Understanding variables"

def test_segment_entries_exceeding_duration():
    entries = [
        TranscriptEntry(
            start_ms=0,
            end_ms=20_000,
            text="Introduction"
        ),
        TranscriptEntry(
            start_ms=20_000,
            end_ms=40_000,
            text="Variables"
        ),
        TranscriptEntry(
            start_ms=40_000,
            end_ms=70_000,
            text="Data types"
        )
    ]

    result = segment_transcript(entries, max_duration_ms=60_000)

    assert len(result) == 2

    assert result[0].start_ms == 0
    assert result[0].end_ms == 40_000
    assert result[0].text == "Introduction Variables"

    assert result[1].start_ms == 40_000
    assert result[1].end_ms == 70_000
    assert result[1].text == "Data types"

def test_segment_invalid_max_duration():
    entries = [
        TranscriptEntry(
            start_ms=0,
            end_ms=10_000,
            text="Introduction"
        )
    ]

    with pytest.raises(ValueError):
        segment_transcript(entries, max_duration_ms=0)

    with pytest.raises(ValueError):
        segment_transcript(entries, max_duration_ms=-1000)