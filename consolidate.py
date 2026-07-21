
import time

import pandas as pd
from openai import OpenAI

import os 
from dotenv import load_dotenv
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

from langchain_openai import ChatOpenAI

from langgraph.prebuilt import create_react_agent

from langgraph_supervisor import create_supervisor

from langchain_core.tools import tool


 

model = ChatOpenAI(model="gpt-4o-mini", temperature=0)

 

@tool

def recent_transactions(account: str) -> str:

    """Return recent transactions for an account id."""

    data = {"A100": "2026-07-01 -5000 ATM; 2026-07-03 -1200 POS; "

                    "2026-07-05 -45000 TRANSFER"}

    return data.get(account, "no transactions found")

 

@tool

def fraud_policy(query: str) -> str:

    """Return the bank's fraud / dispute policy relevant to the query."""

    return ("Transactions above 40000 are flagged as high-value. "

            "Customers may dispute a transaction within 30 days of posting.")

 

txn_agent = create_react_agent(model, tools=[recent_transactions],

    name="txn_agent", prompt="You fetch and summarise account transactions.")

policy_agent = create_react_agent(model, tools=[fraud_policy],

    name="policy_agent", prompt="You answer fraud and dispute policy questions.")

 


supervisor = create_supervisor(

   [txn_agent, policy_agent],

   model=model,

    prompt=("You are a bank operations supervisor. For a customer concern, "

            "use txn_agent to pull transactions and policy_agent to check policy, "

            "then consolidate a single clear answer for the customer."),

).compile()

print("Operations supervisor ready")


result = supervisor.invoke({"messages": [{"role": "user",

    "content": "For account A100, can I dispute my 45000 transfer on 5 July?"}]})

print(result["messages"][-1].content)

 
for m in result["messages"]:

   name = getattr(m, "name", None) or m.type

   snippet = (m.content or "")[:70]

print("[" + str(name) + "] " + snippet)

 

 