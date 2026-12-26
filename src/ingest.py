import csv
import requests
import time
import json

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
    document_type = data.get("document_type", "")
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


if __name__ == "__main__":
    data = fetch_page("https://www.gov.uk/tax-on-pension")
    for s in extract_sections(data, "https://www.gov.uk/tax-on-pension"):
        print(s["url"], "|", s["title"], "|", len(s["html"]), "characters")
