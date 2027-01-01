import os
from dotenv import load_dotenv
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from openai import OpenAI
from functools import cache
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
        max_output_tokens=468,
        temperature=0.2,
        text={"verbosity": "medium"}
    )
    return response.output_text
