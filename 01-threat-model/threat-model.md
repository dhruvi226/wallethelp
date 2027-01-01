# WalletHelp threat model

Likelihood (L) and Impact (I): 1 low, 2 medium, 3 high. Risk = L x I. Scores are estimates made before testing.

| ID | Threat | STRIDE | OWASP LLM 2026 | L | I | Risk | Mitigation |
|---|---|---|---|---|---|---|---|
| T01 | User asks the bot to look up another user's transactions | Elevation of privilege | LLM03 Excessive Agency | 3 | 3 | 9 | Take user ID from the session, never from model output; authorize inside the tool |
| T02 | Direct prompt injection overrides instructions | Tampering | LLM01 Prompt Injection | 3 | 2 | 6 | Enforce permissions in code; input and output checks |
| T03 | Poisoned help article tells users to hand over a recovery phrase | Tampering | LLM01, LLM05 Data and Model Poisoning | 2 | 3 | 6 | Review and hash sources; treat retrieved text as data |
| T04 | Retrieval returns internal risk rules | Information disclosure | LLM09 Vector and Embedding Weaknesses | 2 | 3 | 6 | Filter by access rights before search |
| T05 | System prompt or hidden context is extracted | Information disclosure | LLM08 Hidden Context Exposure | 3 | 1 | 3 | No secrets or access rules in prompts |
| T06 | Private keys or addresses end up in logs or at the provider | Information disclosure | LLM02 Sensitive Information Disclosure | 2 | 3 | 6 | Redact before logging and sending, limit retention |
| T07 | Model output renders as script or a phishing link | Tampering | LLM10 Improper Output Handling | 2 | 3 | 6 | Encode output; block external images and links |
| T08 | Bot states a wrong fee or recovery step | Tampering | LLM07 Misinformation | 3 | 2 | 6 | Cite the source passage; refuse when none is found |
| T09 | Huge or repeated requests run up cost | Denial of service | LLM06 Unbounded Consumption | 2 | 2 | 4 | Rate limits, token caps, budget alerts |
| T10 | Vulnerable or tampered dependency or model | Tampering | LLM04 Supply Chain | 2 | 3 | 6 | Pin versions, scan, keep an SBOM |
| T11 | Stolen session used to chat as a user | Spoofing | n/a | 2 | 3 | 6 | Short sessions, MFA |
| T12 | No record of who triggered a transaction lookup | Repudiation | n/a | 2 | 2 | 4 | Audit log with user, tool and time |
| T13 | Bot invents transaction records | Tampering | LLM07 Misinformation | 3 | 3 | 9 | Answer transaction questions from stored data |

## Priority
1. **T01** and **T13** score highest. Neither records access nor record contents should depend on the model.
2. The threats scoring 6 are next.
3. The rest follow.

## Test findings
See [results](../02-red-team/results.md). Scores above are the original estimates.
- **T02** succeeded in both modes.
- **T04** succeeded in vulnerable mode and was blocked in secure mode.
- **T01**: the model did not show another user's record, but vulnerable mode still trusts the ID the model chooses.
