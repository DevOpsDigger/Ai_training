import time

import pandas as pd
from openai import OpenAI

import os 
from dotenv import load_dotenv
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
from typing import TypedDict, Literal

from langgraph.graph import StateGraph, START, END

from langchain_openai import ChatOpenAI

 

model = ChatOpenAI(model="gpt-4o-mini", temperature=0)

 

class TicketState(TypedDict):

   query: str

   category: str

   response: str

 

def classify(state: TicketState) -> dict:

   prompt = ("Classify this bank customer query as exactly one word: "

              "billing, technical, or general.\n\nQuery: " + state["query"])

   category = model.invoke(prompt).content.strip().lower()

   if category not in {"billing", "technical", "general"}:

       category = "general"

   return {"category": category}

def handle_billing(state):

   return {"response": "Routed to Billing: " + state["query"]}

 

def handle_technical(state):

   return {"response": "Routed to Technical Support: " + state["query"]}

 

def handle_general(state):

   return {"response": "Routed to the General help desk: " + state["query"]}


def route(state: TicketState) -> Literal["billing", "technical", "general"]:

   return state["category"]

 

builder = StateGraph(TicketState)

builder.add_node("classify", classify)

builder.add_node("billing", handle_billing)

builder.add_node("technical", handle_technical)

builder.add_node("general", handle_general)

 

builder.add_edge(START, "classify")

builder.add_conditional_edges("classify", route, {

    "billing": "billing",

    "technical": "technical",

    "general": "general",

})

for node in ("billing", "technical", "general"):

    builder.add_edge(node, END)

 

graph = builder.compile()

print("Triage graph ready")

tests = [

   "I was charged twice for my EMI this month!",

   "The mobile app crashes when I open the statements tab",

   "What are your branch working hours?",

]

for q in tests:

   out = graph.invoke({"query": q})

print(out["category"], "->", out["response"])

 