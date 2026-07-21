import time

import pandas as pd
from openai import OpenAI

import os 
from dotenv import load_dotenv
from json import dumps as json_dumps
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

schema = {

   "type": "object",

   "properties": {

       "customer_name":  {"type": "string"},

       "account_type":   {"type": "string"},

       "issue_category": {"type": "string"},

       "urgency":        {"type": "string", "enum": ["low", "medium", "high"]},

   },

   "required": ["customer_name", "account_type", "issue_category", "urgency"],

   "additionalProperties": False,

}

import json

 

message = ("Hi, this is sahil. My savings account debit card isn't working also my credit card is blocked, and I need it fixed today!")
 

resp = client.chat.completions.create(

   model="gpt-4.1-mini",

   messages=[

       {"role": "system", "content": "Extract structured data from the customer message."},

       {"role": "user",   "content": message},

   ],

   response_format={

       "type": "json_schema",

       "json_schema": {"name": "customer_record", "schema": schema, "strict": True},

   },

   temperature=0,

)

 

record = json.loads(resp.choices[0].message.content)

print(json.dumps(record, indent=2))