#Create the class consultation
class Consultation:

    def __init__(self, knowledge, rules):
        self.knowledge = knowledge
        self.rules = rules

    def choose_symptom(self):

        print("\nSelect the symptom:\n")

        for i, item in enumerate(self.knowledge, start=1):
            print(f"{i}. {item['symptom']}")

        while True:

            try:
                choice = int(input("\nChoice: "))

                if 1 <= choice <= len(self.knowledge):
                    return self.knowledge[choice - 1]

            except ValueError:
                pass

            print("Invalid choice.")

    def ask(self):

        item = self.choose_symptom()

        answer = input(
            f"\n{item['diagnostic_question']} (yes/no): "
        ).strip().lower()

        return item, answer
