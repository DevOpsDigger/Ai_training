import time

import pandas as pd
from openai import OpenAI

import os 
from dotenv import load_dotenv
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

SYSTEM = ("Classify the banking message into exactly one label: "

         "BALANCE, CARD_ISSUE, LOAN, FRAUD, or OTHER. "

         "Reply with only the label, nothing else.")

FEW_SHOTS = [

   ("What's my current account balance?",             "BALANCE"),

   ("My credit card was charged twice for one order", "CARD_ISSUE"),

   ("I want to foreclose my home loan early",          "LOAN"),

   ("Someone withdrew money I did not authorise",      "FRAUD"),

]

 

def build_messages(new_message):

   msgs = [{"role": "system", "content": SYSTEM}]

   for user_text, label in FEW_SHOTS:

       msgs.append({"role": "user", "content": user_text})

       msgs.append({"role": "assistant", "content": label})

   msgs.append({"role": "user", "content": new_message})

   return msgs

tests = [

   "My debit card is stuck in an ATM",

   "Why is there a 2000 rupee deduction I never made?",

   "Do you have branches open on Sunday?",

]

for t in tests:

   r = client.chat.completions.create(

       model="gpt-4.1-mini",

       messages=build_messages(t),

       temperature=0,

       max_tokens=3,

   )

print(f"{r.choices[0].message.content.strip():12s} <- {t}")


