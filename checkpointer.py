import time

import pandas as pd
from openai import OpenAI

import os 
from dotenv import load_dotenv
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
from langgraph.checkpoint.memory import InMemorySaver

from langgraph.prebuilt import create_react_agent

from langchain_openai import ChatOpenAI

from langchain_core.tools import tool

 

@tool

def get_balance(account: str) -> str:

    """Return the balance for a given account id."""
    return {"A100": "12,500", "A200": "3,000"}.get(account, "unknown")

 

model = ChatOpenAI(model="gpt-4o-mini", temperature=0)

agent = create_react_agent(model, tools=[get_balance],

                           checkpointer=InMemorySaver())

print("Agent with memory ready")


config = {"configurable": {"thread_id": "customer-1"}}

r1 = agent.invoke({"messages": [{"role": "user",

                                 "content": "My account is A100."}]}, config)

print(r1["messages"][-1].content)


r2 = agent.invoke({"messages": [{"role": "user",

                                 "content": "What is my balance?"}]}, config)

print(r2["messages"][-1].content)


config2 = {"configurable": {"thread_id": "customer-2"}}

r3 = agent.invoke({"messages": [{"role": "user",

                                 "content": "What is my balance?"}]}, config2)

print(r3["messages"][-1].content)

 