import pytest

from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health_check():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "LessonLens API is running!",
        "status": "healthy"
    }

def test_upload_transcript():
    content = (
        b"1\n"
        b"00:00:01,000 --> 00:00:05,000\n"
        b"Welcome to Python programming.\n"
        b"\n"
        b"2\n"
        b"00:00:06,000 --> 00:00:10,000\n"
        b"Today we will learn about variables.\n"
    )

    response = client.post(
        "/transcripts/upload",
        files={
            "file": (
                "sample.srt",
                content,
                "text/plain"
            )
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["filename"] == "sample.srt"
    assert data["format"] == "srt"
    assert data["total_entries"] == 2
    assert data["total_segments"] >= 1
    assert "transcript_id" in data

def test_get_transcript():
    content = (
        b"1\n"
        b"00:00:01,000 --> 00:00:05,000\n"
        b"Welcome to Python programming.\n"
    )

    upload_response = client.post(
        "/transcripts/upload",
        files={
            "file": ("sample.srt", content, "text/plain")
        }
    )

    transcript_id = upload_response.json()["transcript_id"]

    response = client.get(
        f"/transcripts/{transcript_id}"
    )

    assert response.status_code == 200

    data = response.json()

    assert data["transcript_id"] == transcript_id
    assert data["filename"] == "sample.srt"
    assert data["format"] == "srt"

def test_get_transcript_segments():
    content = (
        b"1\n"
        b"00:00:01,000 --> 00:00:05,000\n"
        b"Welcome to Python programming.\n"
        b"\n"
        b"2\n"
        b"00:00:06,000 --> 00:00:10,000\n"
        b"Today we will learn about variables.\n"
    )

    upload_response = client.post(
        "/transcripts/upload",
        files={
            "file": ("sample.srt", content, "text/plain")
        }
    )

    transcript_id = upload_response.json()["transcript_id"]

    response = client.get(
        f"/transcripts/{transcript_id}/segments"
    )

    assert response.status_code == 200

    data = response.json()

    assert data["transcript_id"] == transcript_id
    assert data["total_segments"] >= 1
    assert len(data["segments"]) >= 1

def test_search_transcript():
    content = (
        b"1\n"
        b"00:00:01,000 --> 00:00:05,000\n"
        b"Welcome to Python programming.\n"
        b"\n"
        b"2\n"
        b"00:00:06,000 --> 00:00:10,000\n"
        b"Today we will learn about variables.\n"
    )

    upload_response = client.post(
        "/transcripts/upload",
        files={
            "file": ("sample.srt", content, "text/plain")
        }
    )

    transcript_id = upload_response.json()["transcript_id"]

    response = client.get(
        f"/transcripts/{transcript_id}/search",
        params={"q": "Python"}
    )

    assert response.status_code == 200

    data = response.json()

    assert data["transcript_id"] == transcript_id
    assert data["query"] == "Python"
    assert data["total_results"] >= 1
    assert "Python" in data["results"][0]["text"]

def test_summarize_transcript():
    content = (
        b"1\n"
        b"00:00:01,000 --> 00:00:05,000\n"
        b"Python is a programming language.\n"
        b"\n"
        b"2\n"
        b"00:00:06,000 --> 00:00:10,000\n"
        b"Variables store data in Python.\n"
    )

    upload_response = client.post(
        "/transcripts/upload",
        files={
            "file": ("sample.srt", content, "text/plain")
        }
    )

    transcript_id = upload_response.json()["transcript_id"]

    response = client.get(
        f"/transcripts/{transcript_id}/summary"
    )

    assert response.status_code == 200

    data = response.json()

    assert data["transcript_id"] == transcript_id
    assert "summary" in data
    assert len(data["summary"]) > 0

def test_export_transcript_json():
    content = (
        b"1\n"
        b"00:00:01,000 --> 00:00:05,000\n"
        b"Welcome to Python programming.\n"
    )

    upload_response = client.post(
        "/transcripts/upload",
        files={
            "file": ("sample.srt", content, "text/plain")
        }
    )

    transcript_id = upload_response.json()["transcript_id"]

    response = client.get(
        f"/transcripts/{transcript_id}/export",
        params={"format": "json"}
    )

    print("Upload status:", upload_response.status_code)
    print("Upload response:", upload_response.json())

    print("Export status:", response.status_code)
    print("Export response:", response.text)

    assert response.status_code == 200
    assert response.headers["content-type"] == "application/json"
    assert "attachment;" in response.headers["content-disposition"]
    assert response.headers["content-disposition"].endswith(".json\"")

    assert response.json()[0]["text"] == "Welcome to Python programming."

def test_export_transcript_csv():
    content = (
        b"1\n"
        b"00:00:01,000 --> 00:00:05,000\n"
        b"Welcome to Python programming.\n"
    )

    upload_response = client.post(
        "/transcripts/upload",
        files={
            "file": ("sample.srt", content, "text/plain")
        }
    )

    transcript_id = upload_response.json()["transcript_id"]

    response = client.get(
        f"/transcripts/{transcript_id}/export",
        params={"format": "csv"}
    )

    assert response.status_code == 200
    assert response.headers["content-type"] == "text/csv; charset=utf-8"
    assert "attachment;" in response.headers["content-disposition"]
    assert response.headers["content-disposition"].endswith(".csv\"")

    assert "start_ms,end_ms,text" in response.text
    assert "Welcome to Python programming." in response.text

def test_get_nonexistent_transcript():
    response = client.get(
        "/transcripts/nonexistent-id"
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Transcript not found"

def test_export_unsupported_format():
    content = (
        b"1\n"
        b"00:00:01,000 --> 00:00:05,000\n"
        b"Welcome to Python programming.\n"
    )

    upload_response = client.post(
        "/transcripts/upload",
        files={
            "file": ("sample.srt", content, "text/plain")
        }
    )

    transcript_id = upload_response.json()["transcript_id"]

    response = client.get(
        f"/transcripts/{transcript_id}/export",
        params={"format": "xml"}
    )

    assert response.status_code == 400
    assert response.json()["detail"] == (
        "Unsupported export format. Use json or csv"
    )

def test_upload_unsupported_file_type():
    content = b"This is a plain text file."

    response = client.post(
        "/transcripts/upload",
        files={
            "file": ("sample.txt", content, "text/plain")
        }
    )

    assert response.status_code == 400
    assert response.json()["detail"] == (
        "Unsupported file format. Only SRT and VTT are allowed."
    )

def test_search_empty_query():
    content = (
        b"1\n"
        b"00:00:01,000 --> 00:00:05,000\n"
        b"Welcome to Python programming.\n"
    )

    upload_response = client.post(
        "/transcripts/upload",
        files={
            "file": ("sample.srt", content, "text/plain")
        }
    )

    transcript_id = upload_response.json()["transcript_id"]

    response = client.get(
        f"/transcripts/{transcript_id}/search",
        params={"q": ""}
    )

    assert response.status_code == 422