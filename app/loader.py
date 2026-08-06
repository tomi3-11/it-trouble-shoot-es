import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
RULES_DIR = BASE_DIR / "knowledge" / "representation"
KNOWLEDGE_DIR = BASE_DIR / "knowledge" / "aquisition"

#Define loader rules and knowledge functions well
def load_rules(category: str):
    path = RULES_DIR / f"{category}_rules.json"

    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


def load_knowledge(category):
    with open(KNOWLEDGE_DIR / f"{category}.json", encoding="utf-8") as f:
        return json.load(f)
