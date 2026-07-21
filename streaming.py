import time
import pandas as pd
from openai import OpenAI
import os 
from dotenv import load_dotenv
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

print("Key loaded:", bool(client.api_key))

stream = client.chat.completions.create(

   model="gpt-4.1-mini",

   messages=[

       {"role": "system", "content": "You are a concise banking assistant."},

       {"role": "user",   "content": "List 3 quick tips to improve my credit score."},

   ],

   stream=True,

)

 

for chunk in stream:

   delta = chunk.choices[0].delta.content

   if delta:

       print(delta, end="", flush=True)

print()


stream = client.chat.completions.create(

   model="gpt-4.1-mini",

   messages=[{"role": "user", "content": "Give me one motivational line about saving money."}],

   stream=True,

)

 

full = ""

for chunk in stream:

   delta = chunk.choices[0].delta.content or ""

   full += delta

   print(delta, end="", flush=True)

 

print("\n\nCaptured length:", len(full), "characters")