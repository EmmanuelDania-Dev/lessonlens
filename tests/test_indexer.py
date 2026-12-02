from app.models.segment import TranscriptSegment
from app.services.indexer import search_segments

def test_search_matching_segment():
    segments = [
        TranscriptSegment(
            start_ms=0,
            end_ms=30_000,
            text="Introduction to Python"
        ),
        TranscriptSegment(
            start_ms=30_000,
            end_ms=60_000,
            text="Understanding JavaScript"
        )
    ]

    result = search_segments(segments, "Python")

    assert len(result) == 1
    assert result[0].text == "Introduction to Python"

def test_search_is_case_insensitive():
    segments = [
        TranscriptSegment(
            start_ms=0,
            end_ms=30_000,
            text="Introduction to PYTHON"
        )
    ]

    result = search_segments(segments, "python")

    assert len(result) == 1
    assert result[0].text == "Introduction to PYTHON"

def test_search_empty_query():
    segments = [
        TranscriptSegment(
            start_ms=0,
            end_ms=30_000,
            text="Introduction to Python"
        )
    ]

    result = search_segments(segments, "")

    assert result == []

def test_search_no_matches():
    segments = [
        TranscriptSegment(
            start_ms=0,
            end_ms=30_000,
            text="Introduction to Python"
        )
    ]

    result = search_segments(segments, "Django")

    assert result == []

