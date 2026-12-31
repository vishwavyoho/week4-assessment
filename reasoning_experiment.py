
problems = [
    "A shop has 20 apples and sells 8. How many remain?",
    "A car travels 60 km in one hour. How far in 3 hours?",
    "Five machines make five products in five minutes. How long do 100 machines take to make 100 products?",
    "A pen costs 10 rupees. What is the cost of 12 pens?",
    "A student scores 80, 90 and 70. Find the average."
]

answers = ["12", "180 km", "5 minutes", "120", "80"]

for i, problem in enumerate(problems):
    print("\nProblem:", problem)

    print("\nPrompt 1: Answer this problem.")
    normal = input("Enter ChatGPT answer: ")

    print("\nPrompt 2: Solve carefully and verify your answer.")
    careful = input("Enter ChatGPT answer: ")

    print("\nCorrect answer:", answers[i])
    print("Normal answer:", normal)
    print("Careful answer:", careful)
