import re

TIMESTAMP_PATTERN = re.compile(
    r"(?:(?P<hours>\d{2,}):)?"
    r"(?P<minutes>\d{2}):"
    r"(?P<seconds>\d{2})"
    r"(?:[,.](?P<milliseconds>\d{1,3}))?"
)

def parse_timestamp(timestamp: str) -> int:
    """
    Convert a timestamp string into milliseconds
    Supports HH:MM:SS,mmm and MM:SS.mmm formats

    """

    match = TIMESTAMP_PATTERN.fullmatch(timestamp.strip())

    if not match:
        raise ValueError("Invalid timestamp format")

    hours = int(match.group("hours") or 0)
    minutes = int(match.group("minutes"))
    seconds = int(match.group("seconds"))

    fraction = match.group("milliseconds") or "0"
    milliseconds = int(fraction.ljust(3, "0"))

    if seconds >= 60:
        raise ValueError("Seconds must be between 0 and 59")

    if hours and minutes >= 60:
        raise ValueError("Minutes must be between 0 and 59")

    total_ms = (
        hours * 3_600_000
        + minutes * 60_000
        + seconds * 1_000
        + milliseconds
    )

    return total_ms


def format_timestamp(milliseconds: int) -> str:
    """
    Convert milliseconds into HH:MM:SS.mmm format
    """

    if not isinstance(milliseconds, int) or isinstance(milliseconds, bool):
        raise TypeError("Milliseconds must be an integer")

    if milliseconds < 0:
        raise ValueError("Milliseconds cannot be negative")

    hours = milliseconds // 3_6000_000
    remaining = milliseconds % 3_600_000

    minutes = remaining // 60_000
    remaining %= 60_000

    seconds = remaining // 1_000
    ms = remaining % 1_000

    return f"{hours:02}:{minutes:02}:{seconds:02}.{ms:03}"

