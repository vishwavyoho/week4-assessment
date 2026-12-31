prompt = "Write a short creative story about a robot helping a student."

for temperature in [0, 0.7, 1.2]:
    for top_p in [0.3, 0.95]:

        print("\nTemperature:", temperature)
        print("Top-p:", top_p)

        for run in range(1, 6):
            print("\nRun:", run)
            print("Prompt:", prompt)

            response = input("Paste ChatGPT response: ")
            print("Response:", response)
