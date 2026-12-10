import json
from pathlib import Path

root = Path(__file__).resolve().parent
library = json.loads((root / "intent_taxonomy.json").read_text(encoding="utf-8"))
expected = ["transit", "reconnaissance", "probe", "strike", "escape"]
actual = [intent["id"] for intent in library["intents"]]
if actual != expected:
    raise SystemExit(f"Unexpected intent IDs: {actual}")
for intent in library["intents"]:
    if set(intent["name"]) != {"en", "zh-CN"}:
        raise SystemExit(f"Missing bilingual name for {intent['id']}")
    if set(intent["definition"]) != {"en", "zh-CN"}:
        raise SystemExit(f"Missing bilingual definition for {intent['id']}")
print("Semantic library JSON is valid and contains all five bilingual intent definitions.")
