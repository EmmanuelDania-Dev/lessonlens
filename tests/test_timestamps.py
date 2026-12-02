
import pytest

from app.utils.timestamps import (
    parse_timestamp,
    format_timestamp
)


def test_parse_timestamp():
    result = parse_timestamp("00:05:12,500")

    assert result == 312500


def test_parse_vtt_timestamp():
    result = parse_timestamp("00:05:12.500")

    assert result == 312500


def test_parse_short_timestamp():
    result = parse_timestamp("05:12.500")

    assert result == 312500


def test_format_timestamp():
    result = format_timestamp(312500)

    assert result == "00:05:12.500"


def test_parse_invalid_timestamp():
    with pytest.raises(ValueError):
        parse_timestamp("invalid")


def test_reject_invalid_seconds():
    with pytest.raises(ValueError):
        parse_timestamp("00:05:75.000")


def test_reject_negative_milliseconds():
    with pytest.raises(ValueError):
        format_timestamp(-1000)


def test_reject_non_integer_milliseconds():
    with pytest.raises(TypeError):
        format_timestamp(1000.5)
