from typing import TypedDict

from langgraph.graph import StateGraph, START, END

from langgraph.checkpoint.memory import InMemorySaver

from langgraph.types import interrupt, Command

 

class State(TypedDict):

   name: str

   greeting: str

 

def ask_name(state: State) -> dict:

   user_name = interrupt("What is your name?")    # pauses here

   return {"name": user_name}

 

def greet(state: State) -> dict:

   return {"greeting": "Hello, " + state["name"] + "!"}

builder = StateGraph(State)

builder.add_node("ask_name", ask_name)

builder.add_node("greet", greet)

builder.add_edge(START, "ask_name")

builder.add_edge("ask_name", "greet")

builder.add_edge("greet", END)

 

graph = builder.compile(checkpointer=InMemorySaver())

print("Graph ready")

config = {"configurable": {"thread_id": "t1"}}

result = graph.invoke({}, config)

print(result["__interrupt__"])


final = graph.invoke(Command(resume="Ada"), config)

print(final["greeting"])

 