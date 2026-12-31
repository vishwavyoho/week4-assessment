
import json
from pydantic import BaseModel, ValidationError

class Resume(BaseModel):
    name: str
    skills: list[str]
    years_experience: int

resumes = [
    "Arun has 2 years of experience in Python and SQL.",
    "Priya has 3 years of experience in Java and Spring Boot.",
    "Rahul has 1 year of experience in HTML, CSS and JavaScript.",
    "Divya has 4 years of experience in Python, Excel and Power BI.",
    "Karthik has 5 years of experience in SQL and Data Analysis."
]

def test_outputs(mode):
    invalid = 0

    print(f"\n--- {mode} MODE ---")

    for resume in resumes:
        print("\nResume:", resume)
        print("Ask ChatGPT to extract name, skills and years_experience.")
        output = input("Paste ChatGPT response: ")

        try:
            data = json.loads(output)
            Resume(**data)
            print("Valid JSON")
        except (json.JSONDecodeError, ValidationError, TypeError):
            print("Invalid output")
            invalid += 1

    print(f"\nInvalid outputs: {invalid}/5")

test_outputs("Plain")
test_outputs("JSON")

