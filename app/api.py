from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware  # ← ADD THIS IMPORT
from pydantic import BaseModel

from app.engine import ExpertSystem
from app.loader import load_knowledge, load_rules


class DiagnosisRequest(BaseModel):
    category: str
    symptom_id: str
    answer: str

app = FastAPI(
    title="IT Troubleshooting Expert System",
    version="1.0.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins (for development)
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods (GET, POST, etc.)
    allow_headers=["*"],  # Allows all headers
)

CATEGORY_MAP = {
    "hardware": "hardware",
    "networking": "networking",
    "operating_system": "operating_system",
    "performance": "performance",
    "peripheral": "peripheral",
    "security": "security",
}

@app.get("/categories")
def get_categories():

    return [
        {
            "id": key,
            "name": key.replace("_", " ").title()
        }
        for key in CATEGORY_MAP
    ]

@app.get("/categories/{category}/symptoms")
def get_symptoms(category: str):

    if category not in CATEGORY_MAP:
        raise HTTPException(
            status_code=404,
            detail="Category not found."
        )

    knowledge = load_knowledge(category)

    return [
        {
            "id": item["id"],
            "symptom": item["symptom"]
        }
        for item in knowledge
    ]

@app.get("/symptoms/{category}/{symptom_id}")
def get_question(category: str, symptom_id: str):

    knowledge = load_knowledge(category)

    item = next(
        (
            x
            for x in knowledge
            if x["id"] == symptom_id
        ),
        None,
    )

    if item is None:
        raise HTTPException(
            status_code=404,
            detail="Symptom not found."
        )

    return {
        "id": item["id"],
        "symptom": item["symptom"],
        "question": item["diagnostic_question"]
    }


@app.post("/diagnose")
def diagnose(request: DiagnosisRequest):

    knowledge = load_knowledge(request.category)
    rules = load_rules(request.category)

    item = next(
        (
            x
            for x in knowledge
            if x["id"] == request.symptom_id
        ),
        None,
    )

    if item is None:
        raise HTTPException(
            status_code=404,
            detail="Symptom not found."
        )

    rule = next(
        (
            r
            for r in rules
            if r["source_reference"] == request.symptom_id
        ),
        None,
    )

    if rule is None:
        raise HTTPException(
            status_code=404,
            detail="Rule not found."
        )

    facts = [rule["conditions"][0]]

    if request.answer.lower() == "no":
        facts.append(rule["conditions"][1])

    expert = ExpertSystem(rules)

    diagnosis = expert.diagnose(facts)

    return diagnosis
