from transformers import pipeline

# BERT: Fill-mask example
fill_mask = pipeline(
    "fill-mask",
    model="bert-base-uncased"
)

result = fill_mask(
    "Artificial intelligence is [MASK]."
)

print("BERT Fill-Mask Result:")
for item in result[:3]:
    print(item["sequence"], item["score"])

# GPT-2: Text generation example
generator = pipeline(
    "text-generation",
    model="gpt2"
)

result = generator(
    "Artificial intelligence will",
    max_new_tokens=40,
    num_return_sequences=1,
    pad_token_id=50256
)

print("\nGPT-2 Text Generation:")
print(result[0]["generated_text"])