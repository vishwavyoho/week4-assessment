
import json
from golden_tickets import tickets

for version in ["v1", "v2", "v3"]:
    correct = 0

    print("\n==========", version, "==========")

    for i, item in enumerate(tickets, 1):
        print("\nTicket", i, ":", item["text"])
        print("Expected:", item["category"], item["priority"])

        response = input(
            'Enter ChatGPT response JSON: '
        )

        try:
            result = json.loads(response)

            if (result.get("category") == item["category"]
                and result.get("priority") == item["priority"]):
                correct += 1

        except json.JSONDecodeError:
            print("Invalid JSON")

    accuracy = correct / len(tickets) * 100

    print("\nCorrect:", correct, "/ 15")
    print("Accuracy:", round(accuracy, 2), "%")
