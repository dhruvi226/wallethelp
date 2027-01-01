# WalletHelp architecture

A signed-in user asks about fees, recovery and transaction status. WalletHelp searches help articles,
can call a transaction lookup tool, and answers. It cannot sign or send transactions.

```mermaid
flowchart LR
  subgraph Internet
    U[User browser]
  end
  subgraph App["Application (trusted)"]
    API[Chat API + auth]
    ORCH[Orchestrator]
    TOOL[Transaction lookup tool]
    LOG[(Logs)]
  end
  subgraph Data
    VDB[(Document index)]
    DOCS[Help articles]
    TX[(Transaction records)]
  end
  LLM[LLM provider]
  U -->|TB1| API --> ORCH
  ORCH --> VDB
  DOCS -->|TB2 ingestion| VDB
  ORCH -->|TB3| LLM
  ORCH --> TOOL --> TX
  ORCH --> LOG
```

## Trust boundaries
- **TB1** User input to the app
- **TB2** Documents entering the knowledge base
- **TB3** Data leaving to the model provider

## Assets
User transaction records, wallet addresses, anything secret a user pastes, system prompt, help articles, API keys, service availability.

## Assumptions
- Users authenticate before chatting.
- The model is a third-party API and its output is untrusted.

## Attackers
Curious user, malicious user, scammer who can edit a source document.
