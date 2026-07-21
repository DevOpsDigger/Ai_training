from typing import TypedDict

from langgraph.graph import StateGraph, START, END

 

class State(TypedDict):

   text: str

   word_count: int

 

def clean_text(state: State) -> dict:

   return {"text": state["text"].strip().lower()}

 

def count_words(state: State) -> dict:

   return {"word_count": len(state["text"].split())}

builder = StateGraph(State)

builder.add_node("clean", clean_text)

builder.add_node("count", count_words)

builder.add_edge(START, "clean")

builder.add_edge("clean", "count")

builder.add_edge("count", END)

 

graph = builder.compile()

print("Graph compiled")

result = graph.invoke({"text": "  Hello LangGraph World  "})

print(result)


print(graph.get_graph().draw_mermaid())


