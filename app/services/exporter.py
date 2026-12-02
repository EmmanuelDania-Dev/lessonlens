import csv
import io
import json
from pathlib import Path

from app.models.segment import TranscriptSegment

EXPORT_DIR = Path("exports")

EXPORT_DIR.mkdir(parents=True, exist_ok=True)

def export_segments_to_json(
    segments: list[TranscriptSegment]
) -> str:

    data = [
        segment.to_dict()
        for segment in segments
    ]

    return json.dumps(data, indent=4)

def save_json_export(
    segments: list[TranscriptSegment],
    filename: str
) -> str:

    if not filename.strip():
        raise ValueError("Filename cannot be empty.")

    if Path(filename).name != filename:
        raise ValueError("Filename must not contain directory paths.")

    if not filename.lower().endswith(".json"):
        filename = f"{filename}.json"

    file_path = EXPORT_DIR / filename

    json_data = export_segments_to_json(segments)

    file_path.write_text(json_data, encoding="utf-8")

    return str(file_path)

def export_segments_to_csv(
    segments: list[TranscriptSegment]
) -> str:

    output = io.StringIO(newline="")

    writer = csv.DictWriter(
        output,
        fieldnames=["start_ms", "end_ms", "text"]
    )
    writer.writeheader()

    for segment in segments:
        writer.writerow(segment.to_dict())


    return output.getvalue()

def save_csv_export(
    segments: list[TranscriptSegment],
    filename: str
) -> str:

    if not filename.strip():
        raise ValueError("Filename cannot be empty.")

    if Path(filename).name != filename:
        raise ValueError("Filename must not contain directory paths.")

    if not filename.lower().endswith(".csv"):
        filename = f"{filename}.csv"

    file_path = EXPORT_DIR / filename

    csv_data = export_segments_to_csv(segments)

    file_path.write_text(csv_data, encoding="utf-8")

    return str(file_path)

