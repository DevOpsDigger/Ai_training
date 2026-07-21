import tiktoken

 

enc = tiktoken.get_encoding("o200k_base")

text = "Generative AI is transforming banking operations."

tokens = enc.encode(text)

 

print("Text          :", text)

print("Token count   :", len(tokens))

print("Token IDs     :", tokens)

pieces = [enc.decode([t]) for t in tokens]

print("Pieces        :", pieces)

short = "Balance?"

long  = "Please summarise the last twelve months of transactions for this account."

for label, s in [("short", short), ("long", long)]:

  print(f"{label:6s} words={len(s.split()):2d}  tokens={len(enc.encode(s)):2d}")


