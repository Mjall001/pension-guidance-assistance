import os
from src.llm_client import get_openai_client
from src.llm_client import generate


def main() -> None:
    generate('Reply in exactly two words.', 'Say hello.')


if __name__ == "__main__":
    main()
