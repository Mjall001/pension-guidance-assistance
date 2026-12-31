import os
from src.llm_client import get_openai_client


def main() -> None:
    client = get_openai_client()
    deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]

    response = client.responses.create(
        model=deployment,
        input="Confirm that Microsoft Entra ID authentication is working in one Sentence.",
    )
    print(response.output_text)


if __name__ == "__main__":
    main()
