from loader import load_rules, load_knowledge
from consultation import Consultation
from engine import ExpertSystem

CATEGORIES = {
    "1": "hardware",
    "2": "networking",
    "3": "operating_system",
    "4": "performance",
    "5": "peripheral",
    "6": "security",
}


def select_category():
    print("=" * 45)
    print("IT Troubleshooting Expert System")
    print("=" * 45)

    print("\nSelect a category:")
    print("1. Hardware")
    print("2. Networking")
    print("3. Operating System")
    print("4. Performance")
    print("5. Peripherals")
    print("6. Security")

    while True:
        choice = input("\nChoice: ").strip()

        if choice in CATEGORIES:
            return CATEGORIES[choice]

        print("Invalid choice.")


def display_results(results):

    print("\n" + "=" * 45)
    print("Diagnosis")
    print("=" * 45)

    if not results:
        print("No diagnosis found.")
        return

    for result in results:
        print(f"\nRule ID: {result['rule_id']}")
        print(f"Cause: {result['cause']}")
        print(f"Recommendation: {result['recommendation']}")
        print(f"Confidence: {result['confidence']}")


def main():

    # Select category
    category = select_category()

    # Load knowledge acquisition
    knowledge = load_knowledge(category)

    # Load production rules
    rules = load_rules(category)

    # Initialize expert system
    expert = ExpertSystem(rules)

    # Consultation
    consultation = Consultation(knowledge, rules)

    # User selects ONE symptom and answers ONE question
    item, answer = consultation.ask()

    # Find the corresponding rule
    rule = next(
        (
            r
            for r in rules
            if r["source_reference"] == item["id"]
        ),
        None,
    )

    if rule is None:
        print("\nNo matching rule found.")
        return

    # Working facts
    facts = []

    # First condition is always the symptom
    facts.append(rule["conditions"][0])

    # Second condition is the possible cause
    # "No" means the cause exists
    if answer == "no":
        facts.append(rule["conditions"][1])

    # Run inference
    results = expert.diagnose(facts)

    # Display diagnosis
    display_results(results)


if __name__ == "__main__":
    main()
