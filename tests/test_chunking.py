"""Tests for chunk_text in src/ingest.py: size limits, overlap and edge cases."""

import pytest

from src.ingest import chunk_text

from src.ingest import extract_sections

LONG_TEXT = " ".join(f"w{i}" for i in range(1200))
NO_TEXT = ""


def test_no_empty_chunk():
    chunks = chunk_text(LONG_TEXT, size=500, overlap=50)
    assert chunks
    for chunk in chunks:
        assert chunk.strip() != ""


@pytest.mark.parametrize("size, overlap, expected", [(500, 50, 3), (300, 30, 5), (100, 0, 12)])
def test_size_and_count(size, overlap, expected):
    chunks = chunk_text(LONG_TEXT, size, overlap)
    assert len(chunks) == expected
    for i, chunk in enumerate(chunks):
        word_count = len(chunk.split())
        assert word_count <= size, f"chunk {i} has {word_count} words (limit {size})"


@pytest.mark.parametrize("size, overlap", [(500, 50), (300, 30), (100, 1)])
def test_overlap_present(size, overlap):
    chunks = chunk_text(LONG_TEXT, size, overlap)
    assert len(chunks) > 1, "Need at least two chunks to check overlap"
    if overlap > 0:
        for i in range(1, len(chunks)):
            prev_chunk = chunks[i-1]
            curr_chunk = chunks[i]
            assert prev_chunk.split(
            )[-overlap:] == curr_chunk.split()[:overlap]


def test_empty_text():
    chunks = chunk_text(NO_TEXT, 50, 5)
    assert chunks == []


@pytest.mark.parametrize("size, overlap", [(500, 550), (300, 330), (100, 100)])
def test_bad_overlap_raises(size, overlap):
    with pytest.raises(ValueError) as excinfo:

        chunk_text(LONG_TEXT, size, overlap)

    assert "overlap" in str(excinfo.value)


def test_no_redundant_last_chunk():
    chunks = chunk_text("a b c d e f g h i j k", 5, 2)
    assert chunks == ["a b c d e", "d e f g h", "g h i j k"]


def test_extract_body_only_page():
    data = {"title": "VAT rates", "details": {"body": "<p>Rates</p>"}}
    sections = extract_sections(data, "https://www.gov.uk/vat-rates")
    assert sections == [{"url": "https://www.gov.uk/vat-rates",
                         "title": "VAT rates", "html": "<p>Rates</p>"}]
