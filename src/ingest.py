import time
import requests
from bs4 import BeautifulSoup

API_PREFIX = "https://www.gov.uk/api/content"


def fetch_page(page_url: str) -> dict:
    api_page = page_url.replace("https://www.gov.uk", API_PREFIX, 1)
    r = requests.get(api_page, timeout=10)
    r.raise_for_status()
    try:
        data = r.json()
    except ValueError as exc:
        raise RuntimeError(
            f"Non-JSON response ({r.status_code}): {r.text[:300]}") from exc
    time.sleep(0.5)

    return data


def extract_sections(data: dict, page_url: str) -> list[dict]:
    title = data.get("title", "")
    details = data.get("details", {})
    # document_type = data.get("document_type", "")
    sections = []

    parts = details.get("parts")
    if parts:
        for part in parts:
            sections.append({
                "url": page_url+"/"+part.get("slug"),
                "title": title + ": " + part.get("title"),
                "html": part.get("body"),
            })
    elif details.get("body"):
        sections.append("body", "")
    else:
        print(f"Warning: no text found at {page_url}, skipping")
    return sections


def clean_html(html: str) -> str:
    text = BeautifulSoup(html, "html.parser").get_text(" ", strip=True)
    return text


def chunk_text(text: str, size: int, overlap: int) -> list[str]:
    if overlap >= size:
        raise ValueError(
            f"overlap ({overlap}) must be smaller than size ({size})")
    chunks = []
    words = text.split()

    for start in range(0, len(words), size-overlap):
        chunks.append(" ".join(words[start: size + start]))
        if start + size >= len(words):
            break

    return chunks


test_chunk4 = "a b c d e f g h i j k"
test_chunk5 = ""
test_chunk6 = "a b c"

if __name__ == "__main__":
    print(chunk_text(test_chunk4, 5, 2))
    print(chunk_text(test_chunk5, 5, 2))
    print(chunk_text(test_chunk6, 5, 5))
