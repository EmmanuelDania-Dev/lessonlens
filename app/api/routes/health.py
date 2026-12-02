from fastapi import APIRouter

router = APIRouter()


@router.get("/")
def health_check():
    return {
        "message": "LessonLens API is running!",
        "status": "healthy"
    }