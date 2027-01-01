import time
import requests
import chromadb
import csv
from src.config import CHUNK_SIZE, CHUNK_OVERLAP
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
        sections.append({
            "url": page_url,
            "title": title,
            "html": details.get("body"),
        })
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


def main() -> None:
    client = chromadb.PersistentClient(path="chroma_db")
    collection = client.get_or_create_collection(
        name="govuk",
        configuration={"hnsw": {"space": "cosine"}},)
    metadatas = []
    ids = []
    documents = []

    with open("data/sources.csv", "r", encoding='utf-8', newline="") as csv_file:

        for row in csv.DictReader(csv_file):
            data = fetch_page(row["URL"])
            sections = extract_sections(data, row["URL"])
            for section in sections:

                text = clean_html(section["html"])
                chunks = chunk_text(text, CHUNK_SIZE, CHUNK_OVERLAP)
                for i, chunk in enumerate(chunks):
                    ids.append(section["url"]+"#"+str(i))
                    documents.append(chunk)
                    metadatas.append({"url": section["url"],
                                      "title": section["title"],
                                      "date_retrieved": row["Date_Retrieved"],
                                      })

        collection.upsert(ids=ids, documents=documents, metadatas=metadatas)
        print(collection.count())


if __name__ == "__main__":
    main()
