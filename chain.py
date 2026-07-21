import json
import time
import pandas as pd
from openai import OpenAI
import os 
from dotenv import load_dotenv
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
 

schema = {

   "type": "object",

   "properties": {

       "reasoning":   {"type": "string", "description": "step-by-step working"},

       "decision":    {"type": "string", "enum": ["ELIGIBLE", "NOT_ELIGIBLE", "NEEDS_REVIEW"]},

       "key_factors": {"type": "array", "items": {"type": "string"}},

   },

   "required": ["reasoning", "decision", "key_factors"],

   "additionalProperties": False,

}

RULES = (

   "Approve (ELIGIBLE) only if BOTH: total EMIs (existing + new) <= 50% of monthly income, "

   "AND credit score >= 700. "

   "If credit score is 650-699, return NEEDS_REVIEW. "

   "Otherwise return NOT_ELIGIBLE."

)

 

SYSTEM = (f"You are a loan pre-check assistant. Rules: {RULES} "

         "Work through the numbers in 'reasoning', then give the final 'decision'.")

applicant = ("Age 34, monthly income 90000, existing EMIs 55000, "

            "requested new loan EMI 20000, credit score 710.")

 

r = client.chat.completions.create(

   model="gpt-4.1-mini",

   messages=[{"role": "system", "content": SYSTEM},

             {"role": "user",   "content": applicant}],

   response_format={"type": "json_schema",

                    "json_schema": {"name": "verdict", "schema": schema, "strict": True}},

   temperature=0,

)

v = json.loads(r.choices[0].message.content)

 

print("DECISION   :", v["decision"])

print("KEY FACTORS:", v["key_factors"])

cases = [

   "Income 120000, existing EMIs 20000, new EMI 15000, credit score 760.", # ELIGIBLE

   "Income 80000, existing EMIs 10000, new EMI 10000, credit score 670.",  # NEEDS_REVIEW

]

for c in cases:

   r = client.chat.completions.create(

       model="gpt-4.1-mini",

       messages=[{"role": "system", "content": SYSTEM}, {"role": "user", "content": c}],

       response_format={"type": "json_schema",

                       "json_schema": {"name": "verdict", "schema": schema, "strict": True}},

       temperature=0,

   )

print(json.loads(r.choices[0].message.content)["decision"], "<-", c[:40], "...")
