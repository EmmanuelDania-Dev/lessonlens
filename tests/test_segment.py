import pytest

from app.models.segment import TranscriptSegment

def test_create_transcript_segment():
    segment = TranscriptSegment(
        start_ms=0,
        end_ms=30000,
        text="Introduction to Python"
    )

    assert segment.start_ms == 0
    assert segment.end_ms == 30000
    assert segment.text == "Introduction to Python"

def test_segment_duration():
    segment = TranscriptSegment(
        start_ms=0,
        end_ms=30000,
        text="Introduction to Python"
    )

    assert segment.duration_ms == 30000

def test_segment_to_dict():
    segment = TranscriptSegment(
        start_ms=0,
        end_ms=30000,
        text="Introduction to Python"
    )

    result = segment.to_dict()

    assert result == {
        "start_ms": 0,
        "end_ms": 30000,
        "text": "Introduction to Python"
    }