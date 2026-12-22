# Threat model
**Assets:** mailbox, calendar, sheet data, OAuth token, API key.

**Trust:** the user, config and code are trusted. Model output and sheet contents are not.

| Threat | Defense | Test |
|---|---|---|
| Injected sheet text sends data outside | Recipient allowlist in code | test_model_obeying_injection_sends_nothing |
| Hidden cc or bcc | All recipient fields checked | test_blocked_recipient |
| Invented tool or argument | Fixed tools, strict schemas | test_unknown_tool_and_extra_argument |
| Action without consent | Approval for every write | test_rejection |
| Draft changed during approval | Re-read and compare SHA-256 | test_draft_edited_during_approval |
| Runaway loop | 10 tool calls, 3 writes per run | test_limits |

Approval covers one call only and is never stored. The prompt warning about untrusted data is a hint, not a defense.

## Remaining risks
- The `gmail.compose` scope itself permits sending. The approval gate is enforced by this code, not by Google.
- Misleading or sensitive text can still go to an allowed recipient if you approve without reading.
- A draft edited in the instant between the last check and the send would not be detected.
- Sheet contents and requests are sent to the model provider.
- `token.json` is stored unencrypted. Protect the machine and revoke access when done.
- Non-English characters appear escaped on the approval screen.
