from app.models.segment import TranscriptSegment

def summarize_transcript(
    segments: list[TranscriptSegment],
    max_sentences: int = 5
) -> str:

    if not segments:
        return ""

    if max_sentences <= 0:
        raise ValueError("Maximum sentences must be greater than zero.")

    transcript_text = " ".join(
        segment.text for segment in segments
    )

    sentences = [
        sentence.strip()
        for sentence in transcript_text.split(".")
        if sentence.strip()
    ]

    selected_sentences = sentences[:max_sentences]

    return ". ".join(
        sentence.rstrip(".!?") for sentence in selected_sentences
    ) + "."