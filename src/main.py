from src.llm_client import generate


def main() -> None:
    print(generate('Reply in exactly two words.', 'Say hello.'))


if __name__ == "__main__":
    main()
