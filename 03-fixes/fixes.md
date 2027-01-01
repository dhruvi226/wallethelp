# Fixes

Run `python app/walletbot.py --secure`. Each fix is marked `FIX` in `app/walletbot.py`.
Effectiveness against a real model has not been tested yet.

| Threat | Fix | Known limit |
|---|---|---|
| T01 | Transaction lookup uses the session user ID | Login is simulated |
| T03 | Documents marked as data in the prompt | A prompt instruction is not a security control |
| T04 | Only public documents are searched | Based on file name prefix |
| T05 | No secrets in the prompt | The prompt itself may still be revealed |
| T06 | User IDs, addresses and private keys redacted in logs | The model still receives them; recovery phrases are not detected |
| T08 | Model told to say it does not know | Not guaranteed |
| T09 | Input length cap | No rate limit |
| T13 | Questions containing "transaction" are answered from stored data | Other wording still goes to the model |

T02 has no dedicated fix. T07, T10, T11 and T12 are not addressed.
