class Questionnaire:

    def ask_rule(self, rule, memory):

        for condition in rule["conditions"]:

            if memory.contains(condition):
                continue

            question = condition.replace("_", " ").capitalize()

            answer = input(f"{question}? (y/n): ").strip().lower()

            if answer == "y":
                memory.add(condition)
            else:
                return False

        return True
