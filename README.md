# Pension Guidance Assistant 

RAG (retrieval augemented generation) assistant built to answer UK pension questions by retrieving official GOV.UK guidance and cites the exact source section for every reply.

**Status:** WIP

## What it does now

- Downloads 9 GOV.UK pension guides through the [GOV.UK Content API](https://content-api.publishing.service.gov.uk/)
- Splits each section into overlapping chunks and stores them in [Chroma](https://docs.trychroma.com/) with their source URL
- Searches them from the command line and prints the closest passages with their URLs

## Setup

```bash
git clone https://github.com/<you>/pension-guidance-assistance.git
cd pension-guidance-assistance
python -m venv .venv
source .venv/Scripts/activate   # Windows (Git Bash)
# source .venv/bin/activate     # macOS / Linux
pip install -r requirements.txt
```

## Usage

```bash
python -m src.ingest                                          # build the index (run once)
python -m src.retrieve "Can I pay into my partner's pension?" # search it
pytest -v                                                     # run the tests
```

## Planned

- Answers based on the retrieved passages with citations
- Refuses personal-advice and out-of-scope requests
- An evaluation dataset measuring accuracy and safety
- Personal data redacted prior to logging

## Data and licence

Guidance retrieved from GOV.UK in December 2026 (dates per page in `data/sources.csv`). Pension rules change, so this is a dated snapshot.

Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).

## Disclaimer

Educational RAG prototype only; not regulated advice.
This repository is not a subtitute for regulated financial, tax, or pension advice. Verify rules against GOV.UK or a qualified adviser. This is not financial advice.
