from fastapi import FastAPI

from app.api.routes import (
    health, 
    transcripts, 
    search,
    summaries,
    exports
)

app = FastAPI(
    title="LessonLens API",
    description="An API for processing, searching, summarizing, and exporting video transcripts",
    version="1.0.0"
)

app.include_router(health.router)
app.include_router(transcripts.router)
app.include_router(search.router)
app.include_router(summaries.router)
app.include_router(exports.router)
