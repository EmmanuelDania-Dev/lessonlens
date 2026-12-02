from app.models.transcript import TranscriptEntry
from app.models.segment import TranscriptSegment

def segment_transcript(
    entries: list[TranscriptEntry],
    max_duration_ms: int = 60_000
) -> list[TranscriptSegment]:
    
    if not entries:
        return []

    if max_duration_ms <= 0:
        raise ValueError("Maximum duration must be greater than zero.")

    segments = []
    current_entries = []

    for entry in entries:
        if not current_entries:
            current_entries.append(entry)
            continue

        projected_duration = entry.end_ms - current_entries[0].start_ms

        if projected_duration > max_duration_ms:
            segment = TranscriptSegment(
                start_ms=current_entries[0].start_ms,
                end_ms=current_entries[-1].end_ms,
                text=" ".join(item.text for item in current_entries)
            )

            segments.append(segment)
            current_entries = [entry]

        else:
            current_entries.append(entry)

    if current_entries:
        segment = TranscriptSegment(
            start_ms=current_entries[0].start_ms,
            end_ms=current_entries[-1].end_ms,
            text=" ".join(item.text for item in current_entries)
        )

        segments.append(segment)

    return segments