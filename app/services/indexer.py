from app.models.segment import TranscriptSegment

def search_segments(
    segments: list[TranscriptSegment],
    query: str
) -> list[TranscriptSegment]:

    query = query.strip().lower()

    if not query:
        return []

    results = []

    for segment in segments:
        if query in segment.text.lower():
            results.append(segment)

    return results