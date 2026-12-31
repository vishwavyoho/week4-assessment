def estimate_cost(input_tokens, output_tokens, price_in, price_out):
    input_cost = (input_tokens / 1_000_000) * price_in
    output_cost = (output_tokens / 1_000_000) * price_out

    return input_cost + output_cost


daily_chats = 1000
days = 30

monthly_input = daily_chats * 1500 * days
monthly_output = daily_chats * 400 * days

price_in = 1.00
price_out = 5.00

monthly_cost = estimate_cost(
    monthly_input,
    monthly_output,
    price_in,
    price_out
)

print("Monthly Input Tokens:", monthly_input)
print("Monthly Output Tokens:", monthly_output)
print("Estimated Monthly Cost: $", monthly_cost)

