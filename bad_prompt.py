bad_prompts = [
    {
        "bad": "Classify this ticket.",
        "improved": """You are a customer support ticket classifier.
Classify the ticket into Billing, Technical, or Account.
Assign priority as Low, Medium, or High.
Return only valid JSON with category and priority fields.
Ticket: My payment was deducted twice."""
    },
    {
        "bad": "Extract information from this resume.",
        "improved": """Extract the candidate's name, skills, and years of experience.
Return only valid JSON.
Use an empty list if skills are missing.
Use 0 if experience is not mentioned.
Resume: Arun has 2 years of experience in Python and SQL."""
    },
    {
        "bad": "Tell me what this customer wants.",
        "improved": """You are a customer support assistant.
Identify the customer's main issue and requested action.
Do not assume missing information.
Return JSON with issue, requested_action, and priority.
Customer: I was charged twice for my subscription.
Please refund the extra payment."""
    }
]

for i, prompt in enumerate(bad_prompts, 1):
    print(f"\nExample {i}")
    print("Bad Prompt:", prompt["bad"])
    print("Improved Prompt:", prompt["improved"])
