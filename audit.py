import time

import pandas as pd
from openai import OpenAI

import os 
from dotenv import load_dotenv
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

from typing import TypedDict

from langgraph.graph import StateGraph, START, END

from langgraph.checkpoint.memory import InMemorySaver

from langgraph.types import interrupt, Command

from langchain_openai import ChatOpenAI

 

model = ChatOpenAI(model="gpt-4o-mini", temperature=0)

 

class LoanState(TypedDict):

   applicant: str

   amount: int

   credit_score: int

   recommendation: str

   final_decision: str

 

def recommend(state: LoanState) -> dict:

   prompt = ("Applicant " + state["applicant"] + " requests " + str(state["amount"]) +

              " with credit score " + str(state["credit_score"]) +

              ". Reply with only one word: APPROVE or DECLINE.")

   return {"recommendation": model.invoke(prompt).content.strip().upper()}

 

def human_approval(state: LoanState) -> dict:

   decision = interrupt({

        "applicant": state["applicant"],

        "amount": state["amount"],

        "model_recommendation": state["recommendation"],

        "instructions": "Reply 'approve', 'decline', or a corrected decision.",

   })

   return {"final_decision": decision.upper()}

 

def finalize(state: LoanState) -> dict:

    print("AUDIT LOG:", state["applicant"], "->", state["final_decision"],

          "(model said " + state["recommendation"] + ")")

    return {}
builder = StateGraph(LoanState)

builder.add_node("recommend", recommend)

builder.add_node("human_approval", human_approval)

builder.add_node("finalize", finalize)

builder.add_edge(START, "recommend")

builder.add_edge("recommend", "human_approval")

builder.add_edge("human_approval", "finalize")

builder.add_edge("finalize", END)

 

graph = builder.compile(checkpointer=InMemorySaver())

print("Approval workflow ready")



config = {"configurable": {"thread_id": "loan-1001"}}

paused = graph.invoke(

    {"applicant": "Meera", "amount": 750000, "credit_score": 640}, config)

print("Paused for review:", paused["__interrupt__"][0].value)


result = graph.invoke(Command(resume="decline"), config)

print("Final decision:", result["final_decision"])


for snap in graph.get_state_history(config):

   tracked = {k: snap.values.get(k) for k in ["recommendation", "final_decision"]}

print(snap.next, "->", tracked)