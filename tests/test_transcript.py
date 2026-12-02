
import pytest

from app.models.transcript import TranscriptEntry


def test_create_transcript_entry():
    entry = TranscriptEntry(
        start_ms=5000,
        end_ms=12500,
        text="Welcome to today's lesson."
    )

    assert entry.start_ms == 5000
    assert entry.end_ms == 12500
    assert entry.text == "Welcome to today's lesson."


def test_calculate_duration():
    entry = TranscriptEntry(
        start_ms=5000,
        end_ms=12500,
        text="Welcome to today's lesson."
    )

    assert entry.duration_ms == 7500


def test_convert_to_dictionary():
    entry = TranscriptEntry(
        start_ms=5000,
        end_ms=12500,
        text="Welcome to today's lesson."
    )

    result = entry.to_dict()

    assert result["start_ms"] == 5000
    assert result["end_ms"] == 12500


def test_reject_invalid_time_range():
    with pytest.raises(ValueError):
        TranscriptEntry(
            start_ms=10000,
            end_ms=5000,
            text="Invalid entry"
        )


def test_reject_empty_text():
    with pytest.raises(ValueError):
        TranscriptEntry(
            start_ms=1000,
            end_ms=2000,
            text="   "
        )
