tests = {
    "Summarisation": """
    Summarise this text in 2 sentences:
    Artificial Intelligence helps businesses automate tasks,
    improve productivity and analyse large amounts of data.
    """,

    "Classification": """
    Classify this ticket as Billing, Technical or Account:
    I was charged twice for my monthly subscription.
    """,

    "Extraction": """
    Extract name, skills and experience:
    My name is Arun. I know Python and SQL.
    I have 2 years of experience.
    """,

    "Translation": """
    Translate into English:
    வணக்கம், நீங்கள் எப்படி இருக்கிறீர்கள்?
    """,

    "Code Generation": """
    Write a Python function to check whether a number is prime.
    """
}

print("LLM CAPABILITIES LAB")
print("=" * 50)

for test, prompt in tests.items():
    print("\nTEST:", test)
    print("PROMPT:", prompt)

    result = input("Paste the LLM response: ")
    rating = int(input("Rate the response (1-5): "))

    print("RESULT:", result)
    print("RATING:", rating)

