# Workspace Ops Agent
A command-line LLM agent that reads a Google Sheet, drafts and sends Gmail messages, and creates Calendar events. Every write needs your approval.

## Flow
```mermaid
flowchart LR
  U[User request] --> M[LLM]
  M -->|proposal| P[Policy checks]
  P --> A[Human approval]
  A --> G[Google APIs]
  G -->|untrusted data| M
```

## Setup (Python 3.11+)
    python -m venv .venv && source .venv/bin/activate
    pip install -r requirements.txt
    cp .env.example .env    # fill in the values
    python -m pytest
    python -m agent.cli --fake "Draft a follow-up to the owner of the overdue task"

`--fake` needs an OpenAI key but no Google account.

## Real Google account
1. In Google Cloud, enable the Sheets, Gmail and Calendar APIs.
2. Set up the OAuth consent screen, add yourself as a test user and create a Desktop app client. Save it here as `credentials.json`.
3. Run the command without `--fake`. Use a test account and made-up data.

## Files
`agent/core.py` safety gate, `agent/apis.py` fake and Google clients, `agent/cli.py` model loop.

See [THREAT_MODEL.md](THREAT_MODEL.md).
