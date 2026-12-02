from fastapi import APIRouter, UploadFile, File, HTTPException
from uuid import uuid4

from pathlib import Path
from app.services.parser import parse_transcript
from app.services.segmenter import segment_transcript
from app.schemas.transcript import (
    TranscriptUploadResponse,
    TranscriptDetailResponse,
    TranscriptSegmentsResponse
)

router = APIRouter(
    prefix="/transcripts",
    tags=["Transcripts"]
)

UPLOAD_DIR = Path("data/uploads")

UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

transcripts_db = {}

@router.post("/upload", response_model=TranscriptUploadResponse)
async def upload_transcript(
    file: UploadFile = File(...)
):

    if not file.filename:
        raise HTTPException(
        status_code=400,
        detail="Filename is required."
    )

    file_format = file.filename.rsplit(".", 1)[-1].lower()

    if file_format not in ["srt", "vtt"]:
        raise HTTPException(
            status_code=400,
            detail="Unsupported file format. Only SRT and VTT are allowed."
        )

    transcript_id = str(uuid4())

    file_path = UPLOAD_DIR / f"{transcript_id}.{file_format}"
    content = await file.read()
    file_path.write_bytes(content)

    entries = parse_transcript(
        str(file_path),
        file_format
    )

    segments = segment_transcript(entries)

    transcripts_db[transcript_id] = {
        "filename": file.filename,
        "format": file_format,
        "entries": entries,
        "segments": segments
    }

    return {
        "transcript_id": transcript_id,
        "filename": file.filename,
        "format": file_format,
        "total_entries": len(entries),
        "message": "Transcript uploaded and parsed successfully.",
        "total_segments": len(segments),
        "segments": [
            segment.to_dict()
            for segment in segments
        ]
    }

@router.get("/{transcript_id}", response_model=TranscriptDetailResponse)
def get_transcript(transcript_id: str):

    transcript = transcripts_db.get(transcript_id)

    if not transcript:
        raise HTTPException(
            status_code=404,
            detail="Transcript not found"
        )

    return {
        "transcript_id": transcript_id,
        "filename": transcript["filename"],
        "format": transcript["format"],
        "total_entries": len(transcript["entries"]),
        "total_segments": len(transcript["segments"])
    }

@router.get("/{transcript_id}/segments", response_model=TranscriptSegmentsResponse)
def get_transcript_segments(transcript_id: str):

    transcript = transcripts_db.get(transcript_id)

    if not transcript:
        raise HTTPException(
            status_code=404,
            detail="Transcript not found"
        )

    segments = transcript["segments"]

    return {
        "transcript_id": transcript_id,
        "total_segments": len(segments),
        "segments": [
            segment.to_dict()
            for segment in segments
        ]
    } 