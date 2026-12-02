import pytest

from app.models.segment import TranscriptSegment
from app.services.summarizer import summarize_transcript

def test_summarize_transcript():
    segments = [
        TranscriptSegment(
            start_ms=0,
            end_ms=30_000,
            text="Python is a programming language. It is beginner friendly."
        ),
        TranscriptSegment(
            start_ms=30_000,
            end_ms=60_000,
            text="Python supports automation. It is widely used."
        )
    ]

    result = summarize_transcript(segments)

    assert result == (
        "Python is a programming language. "
        "It is beginner friendly. "
        "Python supports automation. "
        "It is widely used."
    )

def test_summarize_with_sentence_limit():
    segments = [
        TranscriptSegment(
            start_ms=0,
            end_ms=60_000,
            text=(
                "Python is powerful. "
                "It supports automation. "
                "It is beginner friendly."
            )
        )
    ]

    result = summarize_transcript(segments, max_sentences=2)

    assert result == "Python is powerful. It supports automation."

def test_summarize_empty_segments():
    result = summarize_transcript([])

    assert result == ""

def test_summarize_invalid_sentence_limit():
    segments = [
        TranscriptSegment(
            start_ms=0,
            end_ms=30_000,
            text="Python is powerful."
        )
    ]

    with pytest.raises(ValueError):
        summarize_transcript(segments, max_sentences=0)

    with pytest.raises(ValueError):
        summarize_transcript(segments, max_sentences=-2)