from fastapi import APIRouter, HTTPException, Query

from app.api.routes.transcripts import transcripts_db
from app.services.summarizer import summarize_transcript

router = APIRouter(
    prefix="/transcripts",
    tags=["Summaries"]
)

@router.get("/{transcript_id}/summary")
def get_transcript_summary(
    transcript_id: str,
    max_sentences: int = Query(5, ge=1, le=20)
):

    transcript = transcripts_db.get(transcript_id)

    if not transcript:
        raise HTTPException(
            status_code=404,
            detail="Transcript not found"
        )

    summary = summarize_transcript(
        transcript["segments"],
        max_sentences
    )

    if not summary:
        return {
            "transcript_id": transcript_id,
            "summary": "",
            "message": "No content available to summarize"
        }

    return {
        "transcript_id": transcript_id,
        "max_sentences": max_sentences,
        "summary": summary
    }