import tiktoken

 

enc = tiktoken.get_encoding("o200k_base")

 

# (input_price, output_price) in USD per 1,000,000 tokens

PRICING = {

   "gpt-4.1-nano": (0.10, 0.40),

   "gpt-4.1-mini": (0.40, 1.60),

   "gpt-4.1":      (2.00, 8.00),

    "gpt-4.1-large": (8.00, 32.00),

    "gpt-4o-mini":  (0.40, 1.60),

    "gpt-500-mega": (8.00, 64.00),

}

def estimate(prompt, model, expected_output_tokens=300):

   in_tokens = len(enc.encode(prompt))

   in_price, out_price = PRICING[model]

   cost = (in_tokens / 1_000_000) * in_price \
        + (expected_output_tokens / 1_000_000) * out_price

   return in_tokens, cost

prompt = "Summarise this customer's complaint and suggest a resolution. " * 40

 

print(f"{'model':14s} {'in_tokens':>9s} {'est_cost_usd':>13s}")

for model in PRICING:

   n, cost = estimate(prompt, model)

print(f"{model:14s} {n:9d} {cost:13.6f}")


CALLS_PER_DAY = 5000

DAYS = 30

 

for model in PRICING:

   _, cost = estimate(prompt, model)

   monthly = cost * CALLS_PER_DAY * DAYS

print(f"{model:14s} monthly ~ ${monthly:,.2f}")


BUDGET_PER_CALL = 0.001   # USD

 

def check_budget(prompt, model):

   _, cost = estimate(prompt, model)

   status = "OK" if cost <= BUDGET_PER_CALL else "OVER BUDGET"

   print(f"{model:14s} cost=${cost:.6f}  ->  {status}")

 

for model in PRICING:

 check_budget(prompt, model)