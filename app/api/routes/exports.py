from fastapi import APIRouter, HTTPException, Query, Response

from app.api.routes.transcripts import transcripts_db
from app.services.exporter import (
    export_segments_to_json,
    export_segments_to_csv
)

router = APIRouter(
    prefix="/transcripts",
    tags=["Exports"]
)

@router.get("/{transcript_id}/export")
def export_transcript(
    transcript_id: str,
    export_format: str = Query("json", alias="format")
):

    transcript = transcripts_db.get(transcript_id)

    if not transcript:
        raise HTTPException(
            status_code=404,
            detail="Transcript not found"
        )

    segments = transcript["segments"]

    format = export_format.lower()

    if format == "json":
        content = export_segments_to_json(segments)

        return Response(
            content=content,
            media_type="application/json",
            headers={
                "Content-Disposition": (
                    f'attachment; filename="transcript_{transcript_id}.json"'
                )
            }
        )

    elif format == "csv":
        content = export_segments_to_csv(segments)

        return Response(
            content=content,
            media_type="text/csv",
            headers={
                "Content-Disposition": (
                    f'attachment; filename="transcript_{transcript_id}.csv"'
                )
            }
        )

    else:
        raise HTTPException(
            status_code=400,
            detail="Unsupported export format. Use json or csv"
        )
