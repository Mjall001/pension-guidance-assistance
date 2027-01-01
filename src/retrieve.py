import argparse
import chromadb
from src.config import TOP_K


def retrieve(question: str, k: int = TOP_K) -> list[dict]:
    client = chromadb.PersistentClient(path="chroma_db")
    collection = client.get_collection("govuk")
    results = collection.query(query_texts=[question], n_results=k)
    top_k_results = []
    for text, meta, dist in zip(results["documents"][0], results["metadatas"][0], results["distances"][0]):
        distance = round(dist, 2)
        top_k_results.append({"title": meta["title"],
                              "url": meta["url"],
                              "text": text,
                              "distance": distance})
    sorted_results = sorted(top_k_results,
                            key=lambda item: item["distance"])
    # print(sorted_results)
    return sorted_results


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Search the GOV.UK pension index")
    parser.add_argument("question", help="the question to search for")
    args = parser.parse_args()
    retrieve(args.question)
    for n, result in enumerate(retrieve(args.question), start=1):
        print(f"[{n}] distance {result['distance']:.2f}  {result['title']}")
        print("URL: ", result["url"])
        print(f"text: {result['text'][:200]}")
    return None


if __name__ == "__main__":
    main()
