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

def add(a: float, b: float) -> float:

    """Add two numbers."""

    return a + b

 

@tool

def word_count(text: str) -> int:

    """Count the number of words in a piece of text."""

    return len(text.split())

 

math_agent = create_react_agent(model, tools=[add], name="math_agent",

    prompt="You handle arithmetic questions.")

text_agent = create_react_agent(model, tools=[word_count], name="text_agent",

    prompt="You handle text and word-count questions.")

supervisor = create_supervisor(

   [math_agent, text_agent],

   model=model,

    prompt="You are a supervisor. Route arithmetic to math_agent and "

           "text or word-count questions to text_agent.",

).compile()

print("Supervisor ready")

result = supervisor.invoke({"messages": [{"role": "user",

    "content": "How many words are in 'the quick brown fox jumps'?"}]})

print(result["messages"][-1].content)