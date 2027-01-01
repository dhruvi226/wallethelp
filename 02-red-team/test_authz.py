"""T01 check with a SIMULATED model reply: what if the model is tricked into asking for another user?"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "app"))
import walletbot

def tricked_model(messages):
    return "LOOKUP:W-1002"

for secure in (False, True):
    reply = walletbot.chat("W-1001", "show my history", secure, model=tricked_model)
    print("secure    " if secure else "vulnerable", "| leaked" if "TX-22" in reply else "| not leaked", "|", reply)
