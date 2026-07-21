import time, random

import time

import pandas as pd
from openai import OpenAI

import os 
from dotenv import load_dotenv
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

from openai import OpenAI, RateLimitError, APITimeoutError, APIError

PRICES = {"gpt-4.1-mini": (0.40, 1.60)}  # per 1M tokens (in, out)

 

class ResilientChat:

   def __init__(self, model="gpt-4.1-mini", max_retries=4, timeout=20):

       self.client = OpenAI(timeout=timeout, max_retries=0)  # we do retries ourselves

       self.model = model

       self.max_retries = max_retries

       self.in_tok = 0

       self.out_tok = 0

 

   def complete(self, messages, **kwargs):

       for attempt in range(self.max_retries):

           try:

               r = self.client.chat.completions.create(

                   model=self.model, messages=messages, **kwargs

               )

               self.in_tok  += r.usage.prompt_tokens

               self.out_tok += r.usage.completion_tokens

               return r.choices[0].message.content

           except (RateLimitError, APITimeoutError, APIError) as e:

               wait = min(2 ** attempt + random.random(), 15)

               print(f"  [retry {attempt+1}/{self.max_retries}] {type(e).__name__} -> waiting {wait:.1f}s")

               time.sleep(wait)

       raise RuntimeError("Exhausted retries")

 

   def cost(self):

       pin, pout = PRICES[self.model]

       return (self.in_tok/1_000_000)*pin + (self.out_tok/1_000_000)*pout
   
bot = ResilientChat()

 

questions = [

   "What is a fixed deposit?",

   "How is FD interest taxed in India, in one line?",

   "Name one risk of breaking an FD early.",

]

for q in questions:

   answer = bot.complete(

       [{"role": "user", "content": q}],

       temperature=0, max_tokens=60,

   )

   print("Q:", q)

   print("A:", answer.strip(), "\n")

 

print(f"Total tokens: in={bot.in_tok}, out={bot.out_tok}")

print(f"Session cost: ${bot.cost():.6f}")

