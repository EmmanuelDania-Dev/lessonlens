
from pydantic import BaseModel, ConfigDict


class TranscriptSegmentSchema(BaseModel):
    start_ms: int
    end_ms: int
    text: str


class TranscriptUploadResponse(BaseModel):
    transcript_id: str
    filename: str
    format: str
    total_entries: int
    message: str
    total_segments: int
    segments: list[TranscriptSegmentSchema]


class TranscriptDetailResponse(BaseModel):
    transcript_id: str
    filename: str
    format: str
    total_entries: int
    total_segments: int


class TranscriptSegmentsResponse(BaseModel):
    transcript_id: str
    total_segments: int
    segments: list[TranscriptSegmentSchema]
