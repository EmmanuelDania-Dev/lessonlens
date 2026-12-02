import re

from pathlib import Path

from app.models.transcript import TranscriptEntry
from app.utils.timestamps import parse_timestamp

SRT_TIMESTAMP_PATTERN  = re.compile(
    r"(\d{2}:\d{2}:\d{2},\d{3})\s*-->\s*"
    r"(\d{2}:\d{2}:\d{2},\d{3})"
)

VTT_TIMESTAMP_PATTERN = re.compile(
    r"(?:(?:\d{2,}):)?\d{2}:\d{2}\.\d{3}"
    r"\s*-->\s*"
    r"(?:(?:\d{2,}):)?\d{2}:\d{2}\.\d{3}"
    r"(?:[ \t]+.*)?"
)


def parse_srt_timestamp_line(line: str):
    match = SRT_TIMESTAMP_PATTERN.fullmatch(line.strip())
    if not match:
        raise ValueError("Invalid SRT timestamp format")
    
    start_ms = parse_timestamp(match.group(1))
    end_ms = parse_timestamp(match.group(2))

    return start_ms, end_ms

def parse_vtt_timestamp_line(line: str):
    match = VTT_TIMESTAMP_PATTERN.fullmatch(line.strip())

    if not match:
        raise ValueError("Invalid WebVTT timestamp format")

    timestamps = re.findall(
        r"(?:(?:\d{2,}):)?\d{2}:\d{2}\.\d{3}",
        line
    )

    start_ms = parse_timestamp(timestamps[0])
    end_ms = parse_timestamp(timestamps[1])

    return start_ms, end_ms

def parse_srt(file_path: str) -> list[TranscriptEntry]:
    entries = []

    with open(file_path, "r", encoding="utf-8-sig") as file:
        lines = file.readlines()

    start_ms = None
    end_ms = None
    text_lines = []

    for line in lines:
        line = line.strip()

        if not line:
            continue

        if "-->" in line:

            if start_ms is not None:
                if not text_lines:
                    raise ValueError("Subtitle is missing caption text")
                if end_ms is None:
                    raise ValueError("Subtitle is missing an end timestamp")
                entries.append(
                    TranscriptEntry(
                        start_ms=start_ms,
                        end_ms=end_ms,
                        text=" ".join(text_lines)
                    )
                )

            start_ms, end_ms = parse_srt_timestamp_line(line)
            text_lines = []

        elif line.isdigit():
            continue

        elif start_ms is not None:
            text_lines.append(line)

    if start_ms is not None:
        if not text_lines:
            raise ValueError("Subtitle is missing caption text")
        if end_ms is None:
            raise ValueError("Subtitle is missing an end timestamp")
        entries.append(
            TranscriptEntry(
                start_ms=start_ms,
                end_ms=end_ms,
                text=" ".join(text_lines)
            )
        )

    return entries

def parse_vtt(file_path: str) -> list[TranscriptEntry]:
    entries = []
    
    with open(file_path, "r", encoding="utf-8-sig") as file:
        lines = file.readlines()
    
        start_ms = None
        end_ms = None
        text_lines = []
        inside_note = False
    
        for line in lines:
            line = line.strip()

            if line.startswith("NOTE"):
                inside_note = True
                continue

            if inside_note:
                if not line:
                    inside_note = False

                continue
    
            if line == "WEBVTT":
                continue
    
            if "-->" in line:
    
                if start_ms is not None:
                    if not text_lines:
                        raise ValueError("Subtitle is missing caption text")
                    if end_ms is None:
                        raise ValueError("Subtitle is missing an end timestamp")
                    entries.append(
                        TranscriptEntry(
                            start_ms=start_ms,
                            end_ms=end_ms,
                            text=" ".join(text_lines).strip()
                        )
                    )
    
                start_ms, end_ms = parse_vtt_timestamp_line(line)
                text_lines = []
    
            elif line.isdigit():
                continue
    
            elif start_ms is not None:
                text_lines.append(line)
    
        if start_ms is not None:
            if not text_lines:
                raise ValueError("Subtitle is missing caption text")

            if end_ms is None:
                raise ValueError("Subtitle is missing an end timestamp")
            entries.append(
                TranscriptEntry(
                    start_ms=start_ms,
                    end_ms=end_ms,
                    text=" ".join(text_lines)
                )
            )
    
        return entries

def parse_transcript(
    file_path: str,
    file_format: str
) -> list[TranscriptEntry]:

    file_format = file_format.lower()

    if file_format == "srt":
        return parse_srt(file_path)

    elif file_format == "vtt":
        return parse_vtt(file_path)

    else:
        raise ValueError("Invalid file format.")