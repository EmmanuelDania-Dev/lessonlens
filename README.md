
# LessonLens 🎓

**An API-powered transcript processing and analysis toolkit built with Python and FastAPI.**

LessonLens is a Python-based application that processes video lesson transcripts in SRT and VTT formats. It transforms raw transcript files into structured, searchable segments and provides tools for generating summaries and exporting processed data.

The project was developed as a capstone project for the **FlexiSAF AI Native Python Developer Internship**.

## Problem Statement

Educational videos often contain valuable information spread across lengthy transcripts. Finding specific topics, reviewing important sections, and organizing transcript content can be time-consuming.

LessonLens addresses this problem by providing a structured workflow for uploading, processing, searching, summarizing, and exporting video lesson transcripts.

## Project Objectives

- Parse SRT and VTT transcript files.
- Convert timestamps into a consistent millisecond representation.
- Divide transcript entries into manageable segments.
- Search transcript content using keywords.
- Generate extractive summaries.
- Export processed transcript segments into JSON and CSV formats.
- Expose functionality through a REST API.


## Features

### 1. Transcript Upload
- Upload transcript files through the REST API.
- Supports SRT and VTT file formats.
- Assigns a unique ID to each uploaded transcript.

### 2. Transcript Parsing
- Extracts timestamps and text from transcript files.
- Converts timestamps into milliseconds.
- Validates transcript entries.

### 3. Automatic Segmentation
- Groups transcript entries into manageable segments.
- Uses a configurable maximum segment duration.
- Preserves complete transcript entries when creating segments.

### 4. Transcript Search
- Search transcript segments using keywords.
- Supports case-insensitive matching.
- Returns matching segments with their timestamps.

### 5. Transcript Summarization
- Generates basic extractive summaries from transcript segments.
- Allows users to specify the maximum number of sentences.

### 6. Data Export
- Exports transcript segments as JSON.
- Exports transcript segments as CSV.
- Supports downloadable API responses.

### 7. REST API
- Built with FastAPI.
- Interactive API documentation through Swagger UI.
- Handles invalid requests and missing transcript records.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| FastAPI | REST API development |
| Pydantic | Data validation and request handling |
| Pandas | Data processing toolkit dependency |
| Pytest | Automated testing |
| HTTPX | API integration testing |
| Uvicorn | ASGI development server |
| JSON | Structured data export |
| CSV | Tabular data export |
| Git & GitHub | Version control and project hosting |


## Project Architecture

LessonLens follows a modular architecture that separates API endpoints, business logic, data models, and utility functions.

### Project Structure

```text
lessonlens/
│
├── app/
│   ├── api/
│   │   └── routes/
│   │       ├── health.py
│   │       ├── transcripts.py
│   │       ├── search.py
│   │       ├── summaries.py
│   │       └── exports.py
│   │
│   ├── core/
│   │   └── config.py
│   │
│   ├── models/
│   │   ├── transcript.py
│   │   └── segment.py
│   │
│   ├── schemas/
│   │   └── transcript.py
│   │
│   ├── services/
│   │   ├── parser.py
│   │   ├── segmenter.py
│   │   ├── indexer.py
│   │   ├── summarizer.py
│   │   └── exporter.py
│   │
│   ├── utils/
│   │   └── timestamps.py
│   │
│   └── main.py
│
├── data/
│   ├── samples/
│   └── uploads/
│
├── exports/
├── tests/
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

### Core Processing Workflow

The application processes transcripts through the following stages:

1. **Upload:** Accepts an SRT or VTT transcript through the API.
2. **Parse:** Extracts transcript entries containing start timestamps, end timestamps, and text.
3. **Validate:** Checks transcript entry data and timestamp consistency.
4. **Segment:** Groups transcript entries into larger segments based on the configured duration limit.
5. **Store:** Keeps processed transcript data in the application's in-memory storage.
6. **Search:** Finds segments containing a requested keyword.
7. **Summarize:** Generates an extractive summary from transcript segments.
8. **Export:** Converts transcript segments into downloadable JSON or CSV files.

### Design Decisions

- **Modular architecture:** Separates responsibilities into dedicated modules to improve maintainability and testability.
- **FastAPI:** Provides a lightweight REST API with automatic interactive documentation.
- **Dataclasses:** Represents transcript entries and segments using structured Python objects.
- **Millisecond timestamps:** Provides a consistent time representation for processing and segment calculations.
- **In-memory storage:** Keeps the initial implementation simple without requiring database configuration.
- **JSON and CSV exports:** Supports both structured data exchange and spreadsheet-friendly output.


## Installation and Setup

Follow these steps to run LessonLens locally.

### Prerequisites

Make sure you have the following installed:

- Python 3.10 or higher
- Git
- pip (Python package installer)

### 1. Clone the Repository

```bash
git clone https://github.com/EmmanuelDania-Dev/lessonlens.git
```

Navigate into the project directory:

```bash
cd lessonlens
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the virtual environment.

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

**Windows Command Prompt:**

```cmd
.venv\Scripts\activate.bat
```

**Linux/macOS:**

```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Start the Application

Run the development server:

```bash
uvicorn app.main:app --reload
```

### 5. Access the API

Once the server starts, access the following URLs:

| Resource | URL |
|---|---|
| API Base URL | http://127.0.0.1:8000 |
| Swagger UI | http://127.0.0.1:8000/docs |
| ReDoc | http://127.0.0.1:8000/redoc |
| Health Check | http://127.0.0.1:8000/ |

Swagger UI provides an interactive interface for testing the available API endpoints.


## API Reference

LessonLens exposes the following REST API endpoints.

All endpoints can be tested interactively through Swagger UI at:

`http://127.0.0.1:8000/docs`

### Available Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check API health |
| POST | `/transcripts/upload` | Upload and process an SRT or VTT transcript |
| GET | `/transcripts/{transcript_id}` | Retrieve transcript information |
| GET | `/transcripts/{transcript_id}/segments` | Retrieve transcript segments |
| GET | `/transcripts/{transcript_id}/search?q={query}` | Search transcript segments |
| GET | `/transcripts/{transcript_id}/summary` | Generate an extractive summary |
| GET | `/transcripts/{transcript_id}/export?format=json` | Export segments as JSON |
| GET | `/transcripts/{transcript_id}/export?format=csv` | Export segments as CSV |

### Endpoint Details

#### 1. Health Check

**GET** `/`

Checks whether the API is running.

#### 2. Upload Transcript

**POST** `/transcripts/upload`

Accepts an SRT or VTT file using multipart form data.

**Request field:**
- `file`: Transcript file.

**Successful response includes:**
- Transcript ID
- Original filename
- File format
- Total transcript entries
- Total generated segments
- Processed segments

#### 3. Retrieve Transcript

**GET** `/transcripts/{transcript_id}`

Returns metadata for an uploaded transcript.

#### 4. Retrieve Segments

**GET** `/transcripts/{transcript_id}/segments`

Returns all processed segments belonging to a transcript.

#### 5. Search Transcript

**GET** `/transcripts/{transcript_id}/search`

**Query parameter:**
- `q`: Keyword or phrase to search for.

Returns matching transcript segments.

#### 6. Generate Summary

**GET** `/transcripts/{transcript_id}/summary`

**Query parameter:**
- `max_sentences`: Maximum number of sentences in the summary. Defaults to 5, with an allowed range of 1–20.

#### 7. Export Transcript

**GET** `/transcripts/{transcript_id}/export`

**Query parameter:**
- `format`: Export format. Supported values are `json` and `csv`. Defaults to `json`.

Returns a downloadable file containing the processed transcript segments.

### HTTP Status Codes

| Status Code | Meaning |
|---|---|
| 200 | Request successful |
| 400 | Invalid file format or unsupported export format |
| 404 | Transcript not found |
| 422 | Request validation error |


## Sample Inputs and Outputs

### Sample Input

The project includes a sample SRT transcript at:

`data/samples/sample.srt`

The sample contains four transcript entries discussing Python programming, variables, and data types.

### Transcript Upload Example

**Endpoint:** `POST /transcripts/upload`

**Input:** `sample.srt`

**Successful Response (HTTP 200):**

```json
{
  "transcript_id": "GENERATED_TRANSCRIPT_ID",
  "filename": "sample.srt",
  "format": "srt",
  "total_entries": 4,
  "message": "Transcript uploaded and parsed successfully.",
  "total_segments": 1,
  "segments": [
    {
      "start_ms": 1000,
      "end_ms": 22000,
      "text": "Welcome to Python programming. Today, we will learn about variables and data types. Variables are used to store information in a program. Python supports strings, integers, floats, and booleans."
    }
  ]
}
```

The transcript ID is generated automatically for each upload.

In this example, four transcript entries were successfully parsed and combined into one segment because their combined duration was within the default segmentation limit.

### Transcript Search Example

**Endpoint:** `GET /transcripts/{transcript_id}/search`

**Query parameter:**

```text
q=variables
```

**Successful Response (HTTP 200):**

```json
{
  "transcript_id": "GENERATED_TRANSCRIPT_ID",
  "query": "variables",
  "total_results": 1,
  "results": [
    {
      "start_ms": 1000,
      "end_ms": 22000,
      "text": "Welcome to Python programming. Today, we will learn about variables and data types. Variables are used to store information in a program. Python supports strings, integers, floats, and booleans."
    }
  ]
}
```

LessonLens performs case-insensitive keyword matching and returns the matching segments with their timestamps.


### Transcript Summarization Example

**Endpoint:** `GET /transcripts/{transcript_id}/summary`

**Query parameter:**

```text
max_sentences=2
```

**Successful Response (HTTP 200):**

```json
{
  "transcript_id": "GENERATED_TRANSCRIPT_ID",
  "max_sentences": 2,
  "summary": "Welcome to Python programming. Today, we will learn about variables and data types."
}
```

LessonLens currently uses a basic extractive summarization approach that selects sentences from the original transcript content. The maximum number of sentences can be configured through the `max_sentences` parameter.


### Transcript Export Examples

LessonLens supports exporting processed transcript segments in JSON and CSV formats.

**Endpoint:** `GET /transcripts/{transcript_id}/export`

#### JSON Export

**Request parameter:**

```text
format=json
```

Returns a downloadable JSON file containing the transcript segments.

#### CSV Export

**Request parameter:**

```text
format=csv
```

**Sample CSV Output:**

```csv
start_ms,end_ms,text
1000,22000,"Welcome to Python programming. Today, we will learn about variables and data types. Variables are used to store information in a program. Python supports strings, integers, floats, and booleans."
```

Both export formats return downloadable file responses with HTTP 200 when successful.


## Running Tests

LessonLens includes automated tests covering its core processing logic and API functionality.

The test suite uses **pytest** and includes unit tests and API integration tests.

### Run the Complete Test Suite

From the project root, execute:

```bash
pytest -v
```

### Run API Tests Only

```bash
pytest tests/test_api.py -v
```

### Test Coverage Areas

- Timestamp parsing and formatting.
- SRT and VTT transcript parsing.
- Transcript segmentation.
- Transcript keyword searching.
- Extractive summarization.
- JSON and CSV exports.
- API endpoints and request validation.
- Error handling for invalid requests and unsupported formats.

The complete test suite currently contains **72 passing tests**.


## Core Functions and Processing Logic

LessonLens separates its processing responsibilities into dedicated Python modules.

### 1. Timestamp Utilities — `app/utils/timestamps.py`

Responsible for converting transcript timestamps into milliseconds and formatting millisecond values into readable timestamps.

Key functions:
- `parse_timestamp()`: Converts supported timestamp formats into milliseconds.
- `format_timestamp()`: Converts milliseconds into a formatted timestamp.

### 2. Transcript Parser — `app/services/parser.py`

Responsible for reading and extracting transcript entries from SRT and VTT files.

Key functions:
- `parse_srt()`: Parses SRT transcript files.
- `parse_vtt()`: Parses WebVTT transcript files.
- `parse_transcript()`: Selects the appropriate parser based on the supplied file format.

### 3. Transcript Segmenter — `app/services/segmenter.py`

Responsible for grouping transcript entries into larger segments.

Key function:
- `segment_transcript()`: Groups entries according to a configurable maximum duration while preserving complete transcript entries.

### 4. Transcript Indexer — `app/services/indexer.py`

Responsible for searching processed transcript segments.

Key function:
- `search_segments()`: Performs case-insensitive substring matching and returns matching segments.

### 5. Transcript Summarizer — `app/services/summarizer.py`

Responsible for generating basic extractive summaries.

Key function:
- `summarize_transcript()`: Selects sentences from transcript segments according to a configurable maximum sentence count.

### 6. Transcript Exporter — `app/services/exporter.py`

Responsible for converting processed segments into downloadable data formats.

Key functions:
- `export_segments_to_json()`: Serializes transcript segments into JSON.
- `export_segments_to_csv()`: Converts transcript segments into CSV.
- `save_json_export()`: Saves JSON exports to the exports directory.
- `save_csv_export()`: Saves CSV exports to the exports directory.

### 7. API Routes — `app/api/routes/`

Expose the processing functionality through HTTP endpoints.

The route modules handle transcript uploads, retrieval, searching, summarization, and exporting.


## Limitations and Future Improvements

### Current Limitations

Although LessonLens provides a functional transcript processing workflow, some limitations remain:

- **In-memory storage:** Uploaded transcript records are stored in memory and are lost when the application restarts.
- **Basic search:** Searching currently uses case-insensitive substring matching rather than a dedicated full-text search index.
- **Extractive summarization:** Summaries are generated by selecting sentences from the original transcript rather than using semantic or AI-based summarization.
- **File validation:** Additional file size limits and content validation can improve upload security and reliability.
- **Scalability:** The current storage approach is intended for a small-scale demonstration rather than large production workloads.

### Future Improvements

Potential improvements for future versions include:

- Integrating SQLite or PostgreSQL for persistent transcript storage.
- Implementing a more advanced search index.
- Introducing AI-assisted transcript summarization and chapter generation.
- Adding transcript authentication and user accounts.
- Supporting additional transcript formats.
- Improving upload validation and error handling.
- Adding more detailed processing analytics and reporting.


## Author

**Emmanuel Dania**

Backend Developer | Python Developer

GitHub: [EmmanuelDania-Dev](https://github.com/EmmanuelDania-Dev)


## Project Presentation

The LessonLens capstone presentation explains the project's objectives, architecture, processing workflow, API functionality, testing results, limitations, and future improvements.

[View LessonLens Presentation (PDF)](docs/LessonLens_Presentation_Updated.pdf)

## Project Demo

Watch the LessonLens API demonstration to see transcript uploading, parsing, segmentation, keyword searching, summary generation, and JSON/CSV exports in action.

[Watch LessonLens Demo Video](https://drive.google.com/file/d/16SHbPVQJOKO7rCMEqhn-WTlh_l_Mc6oT/view?usp=sharing)

## Acknowledgements

This project was developed as the capstone project for the **FlexiSAF AI Native Python Developer Internship**.

Special thanks to FlexiSAF for providing the learning opportunity and practical development experience.
