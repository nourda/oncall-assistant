# On-call Assistant

Helps on-call engineers fix incidents faster. When an alert arrives, it reads the logs, searches the runbooks, suggests a fix and waits for the engineer to approve it on a web page.

**Status:** in development. Only the project setup and design exist so far.

![Architecture](docs/architecture.svg)

- [Customer brief](docs/brief.md)
- [Architecture](docs/architecture.md)
- [Decisions](docs/adr/)

## Setup

You need Git and Python 3.12 or newer.

```bash
git clone https://github.com/nourda/oncall-assistant.git
cd oncall-assistant
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
uvicorn oncall_assistant.main:app --reload --port 8080
```

To check it, run `which python`. The path should end with `.venv/bin/python`.
