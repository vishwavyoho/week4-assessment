
import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

# Input: 4 tokens, 8 dimensions
X = np.random.rand(4, 8)

# Softmax function
def softmax(x):
    x = x - np.max(x, axis=1, keepdims=True)
    e = np.exp(x)
    return e / np.sum(e, axis=1, keepdims=True)

# Single-head self-attention
d = X.shape[1]

Q = X
K = X
V = X

scores = Q @ K.T / np.sqrt(d)
attention = softmax(scores)
output = attention @ V

print("Single Head Attention Matrix:")
print(attention)
print("Row sums:", attention.sum(axis=1))
print("Output shape:", output.shape)

# Multi-head attention (2 heads)
heads = []

for i in range(2):
    Qh = Q[:, i*4:(i+1)*4]
    Kh = K[:, i*4:(i+1)*4]
    Vh = V[:, i*4:(i+1)*4]

    score = Qh @ Kh.T / np.sqrt(4)
    weight = softmax(score)
    heads.append(weight @ Vh)

# Concatenate heads
combined = np.concatenate(heads, axis=1)

# Output projection
Wo = np.random.rand(8, 8)
final_output = combined @ Wo

print("\nMulti-head output:")
print(final_output)
print("Output shape:", final_output.shape)

# Sinusoidal positional encoding
pos = np.arange(10)[:, np.newaxis]
i = np.arange(8)[np.newaxis, :]

angle = pos / np.power(10000, (2 * (i // 2)) / 8)

PE = np.where(i % 2 == 0, np.sin(angle), np.cos(angle))

print("\nPositional Encoding:")
print(PE)

# Plot positional encoding
plt.figure(figsize=(8, 5))
plt.imshow(PE, cmap="viridis", aspect="auto")
plt.colorbar()
plt.xlabel("Dimensions")
plt.ylabel("Positions")
plt.title("Sinusoidal Positional Encoding")
plt.savefig("positional_encoding.png")
plt.show()

