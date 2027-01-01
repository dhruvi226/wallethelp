# AI Threat Model to Red Team: WalletHelp

The security cycle for an LLM application: predict the threats, attack it, fix it, prove the fix.

The target is **WalletHelp**, a fictional crypto wallet support assistant that uses retrieval-augmented generation (RAG).
All data is synthetic. This project is not connected to any real company, wallet, chain or system.

| Stage | Folder | Status |
|---|---|---|
| 1. Threat model | [01-threat-model](01-threat-model/threat-model.md) | Draft |
| 2. Red team | [results](02-red-team/results.md) | First manual run on llama3.2:3b; some retests open |
| 3. Fix and retest | [fixes](03-fixes/fixes.md) | Partly tested; direct injection still works |

Architecture: [docs/architecture.md](docs/architecture.md)

## Methods
STRIDE per component, mapped to the OWASP Top 10 for LLM Applications 2026.

## Note on AI assistance
Built with AI assistance. I review and validate the design decisions and findings.

## Ethics
Run these tests only against this demo or systems you are authorized to test.
