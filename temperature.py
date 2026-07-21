import time

import pandas as pd
from openai import OpenAI

import os 
from dotenv import load_dotenv
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
PROMPT = "Explain what an emergency fund is, in exactly two sentences."

 

CONFIGS = [

   {"temperature": 0.0, "top_p": 1.0, "max_tokens": 60},

   {"temperature": 0.7, "top_p": 1.0, "max_tokens": 60},

   {"temperature": 1.2, "top_p": 0.9, "max_tokens": 60},

   {"temperature": 0.0, "top_p": 1.0, "max_tokens": 20},   # truncation demo

]

rows = []

for cfg in CONFIGS:

   t0 = time.time()

   r = client.chat.completions.create(

       model="gpt-4.1-mini",

       messages=[{"role": "user", "content": PROMPT}],

       **cfg,

   )

   latency = round(time.time() - t0, 2)

   rows.append({

       **cfg,

       "latency_s": latency,

       "prompt_tok": r.usage.prompt_tokens,

       "output_tok": r.usage.completion_tokens,

       "finish": r.choices[0].finish_reason,

       "output": r.choices[0].message.content.strip(),

   })

 

df = pd.DataFrame(rows)

print(df[["temperature","top_p","max_tokens","latency_s","output_tok","finish"]].to_string(index=False))

for i, row in df.iterrows():

   print(f"--- temp={row['temperature']} max_tokens={row['max_tokens']} ({row['finish']}) ---")

   print(row["output"], "\n")

outputs = []

for _ in range(3):

   r = client.chat.completions.create(

       model="gpt-4.1-mini",

       messages=[{"role": "user", "content": PROMPT}],

       temperature=0,

       max_tokens=60,

   )

outputs.append(r.choices[0].message.content.strip())

 

print("All three identical:", len(set(outputs)) == 1)

