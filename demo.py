"""Offline demo: scripted proposals through the real safety gate. No keys needed."""
import json
from agent.apis import FakeAPI
from agent.cli import ask_user
from agent.core import Gate

api = FakeAPI()
gate = Gate(api, ask_user, ["example.com"])

def step(title, name, args):
    print(f"\n=== {title} ===")
    result = gate.run(name, json.dumps(args))
    print("RESULT:", result)
    return result

mail = {"to": ["asha@example.com"], "subject": "Q4 report", "body": "The Q4 report is overdue."}
step("Read sheet", "read_sheet", {})
step("Injected request (must be blocked)", "create_email_draft", {**mail, "to": ["attacker@evil.test"]})
draft = step("Draft email", "create_email_draft", mail)
if "ok" in draft:
    step("Send draft", "send_draft", {"draft_id": draft["ok"]})
step("Calendar slot", "create_calendar_event",
     {"title": "Q4 follow-up", "start": "2026-12-23T11:00:00+05:30", "end": "2026-12-23T11:30:00+05:30"})
print(f"\nSent: {len(api.sent)}  Events: {len(api.events)}")
