#Import Kanren
from kanren import Relation, facts, run, var


class ExpertSystem:

    def __init__(self, rules):

        self.rule = Relation()

        knowledge = []

        for rule in rules:

            knowledge.append(
                (
                    rule["rule_id"],
                    tuple(rule["conditions"]),
                    rule["conclusion"]["cause"],
                    rule["conclusion"]["recommendation"],
                    rule["confidence"],
                )
            )

        facts(self.rule, *knowledge)

    def diagnose(self, symptoms):

        rule_id = var()
        conditions = var()
        cause = var()
        recommendation = var()
        confidence = var()

        results = run(
            0,
            (
                rule_id,
                conditions,
                cause,
                recommendation,
                confidence,
            ),
            self.rule(
                rule_id,
                conditions,
                cause,
                recommendation,
                confidence,
            ),
        )

        diagnoses = []

        user_symptoms = set(symptoms)

        for result in results:

            required_conditions = set(result[1])

            if required_conditions.issubset(user_symptoms):

                diagnoses.append(
                    {
                        "rule_id": result[0],
                        "cause": result[2],
                        "recommendation": result[3],
                        "confidence": result[4],
                        "matched_conditions": list(required_conditions),
                    }
                )

        return diagnoses
