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

 

class LoanState(TypedDict):

   applicant: str

   amount: int

   validated: bool

   credit_score: int

   decision: str

 

def validate(state: LoanState) -> dict:

    print(">> validating application")

    assert state["amount"] > 0, "amount must be positive"
    return {"validated": True}

_attempts = {"credit_check": 0}   # module-level counter to fake a flaky API

 
def credit_check(state: LoanState) -> dict:

    _attempts["credit_check"] += 1

    print(">> credit_check attempt #" + str(_attempts["credit_check"]))

    if _attempts["credit_check"] == 1:

       raise RuntimeError("Credit bureau API timed out")   # transient failure

    return {"credit_score": 720}

 

def decide(state: LoanState) -> dict:

    print(">> making decision")
 
    return {"decision": "approved" if state["credit_score"] >= 700 else "declined"}


builder = StateGraph(LoanState)

builder.add_node("validate", validate)

builder.add_node("credit_check", credit_check)

builder.add_node("decide", decide)

builder.add_edge(START, "validate")

builder.add_edge("validate", "credit_check")

builder.add_edge("credit_check", "decide")

builder.add_edge("decide", END)

 

graph = builder.compile(checkpointer=InMemorySaver())

print("Durable pipeline ready")


config = {"configurable": {"thread_id": "loan-42"}}

try:

    graph.invoke({"applicant": "Neha", "amount": 200000}, config)

except RuntimeError as e:

    print("Run failed:", e)


snapshot = graph.get_state(config)

print("validated so far:", snapshot.values.get("validated"))

print("next node to run:", snapshot.next)


result = graph.invoke(None, config)

print("Decision:", result["decision"])

_attempts["credit_check"] = 1   # skip the simulated failure this time

config2 = {"configurable": {"thread_id": "loan-99"}}

for chunk in graph.stream({"applicant": "Raj", "amount": 100000},

                         config2, stream_mode="updates"):

   print(chunk)

 
