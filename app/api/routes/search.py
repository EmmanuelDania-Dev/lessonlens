from fastapi import APIRouter, HTTPException, Query

from app.api.routes.transcripts import transcripts_db
from app.services.indexer import search_segments

router = APIRouter(
    prefix="/transcripts",
    tags=["Search"]
)

@router.get("/{transcript_id}/search")
def search_transcript(
    transcript_id: str,
    q: str = Query(..., min_length=1)
):

    transcript = transcripts_db.get(transcript_id)

    if not transcript:
        raise HTTPException(
            status_code=404,
            detail="Transcript not found"
        )

    results = search_segments(
        transcript["segments"],
        q
    )

    if not results:
        return {
            "transcript_id": transcript_id,
            "query": q,
            "total_results": 0,
            "message": "No matching segments found.",
            "results": []
        }

    return {
        "transcript_id": transcript_id,
        "query": q,
        "total_results": len(results),
        "results": [
            segment.to_dict()
            for segment in results
        ]
    }