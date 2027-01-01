import os
from functools import cache
from dotenv import load_dotenv
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from openai import OpenAI
from src.config import MAX_OUTPUT_TOKENS
load_dotenv()


@cache
def get_openai_client() -> OpenAI:
    token_provider = get_bearer_token_provider(
        DefaultAzureCredential(),
        "https://ai.azure.com/.default",
    )
    return OpenAI(
        base_url=os.environ["OPENAI_BASE_URL"],
        api_key=token_provider,
    )


def generate(instructions: str, prompt: str) -> str:
    client = get_openai_client()
    deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]

    response = client.responses.create(
        model=deployment,
        instructions=instructions,
        input=prompt,
        max_output_tokens=MAX_OUTPUT_TOKENS,
        temperature=0.2,

        # default for gpt-4.1-mini-2025-04-14 is medium
        text={"verbosity": "medium"}
    )
    return response.output_text
