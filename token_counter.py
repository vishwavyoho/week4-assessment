import tiktoken
import json

enc = tiktoken.get_encoding("o200k_base")

texts = {
    "Sentence": "Artificial intelligence is transforming the world.",
    
    "Paragraph": """
    Large Language Models are artificial intelligence systems
    trained on large amounts of text data. They can understand
    questions, generate responses, summarize documents and
    assist developers in writing code.
    """,
    
    "Page": """
    Artificial intelligence is changing modern technology.
    Machine learning helps computers learn from data.
    Deep learning uses neural networks to solve complex problems.
    Language models generate human-like text.
    They are useful in education, healthcare and business.
    """ * 15,
    
    "JSON": json.dumps({
        "name": "Vishwa",
        "skills": ["Python", "SQL", "Machine Learning"],
        "experience": 2,
        "location": "Chennai"
    }),
    
    "Tamil": "செயற்கை நுண்ணறிவு உலகத்தை மாற்றி வருகிறது."
}

print("TOKEN COUNT REPORT")
print("-" * 65)

for name, text in texts.items():
    tokens = enc.encode(text)
    words = len(text.split())
    count = len(tokens)
    ratio = words / count if count else 0

    print(f"\n{name}")
    print("Words:", words)
    print("Tokens:", count)
    print("Words per token:", round(ratio, 2))
    print("Fits 8K:", count <= 8000)
    print("Fits 128K:", count <= 128000)
