import time
import pandas as pd
from openai import OpenAI
import os 
from dotenv import load_dotenv
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

from pydantic import BaseModel, Field

from typing import Optional, Literal

 

class Complaint(BaseModel):

   """Structured view of a customer complaint."""

   product: Literal["savings", "credit_card", "loan", "app", "other"] = Field(

       description="the banking product the complaint is about")

   issue_summary: str = Field(description="one short sentence describing the issue")

   sentiment: Literal["positive", "neutral", "negative"]

   urgency: Literal["low", "medium", "high"]

   account_last4: Optional[str] = Field(default=None, description="last 4 digits if mentioned")

 

print("schema ready")

from langchain.chat_models import init_chat_model

 

model = init_chat_model("gpt-4o-mini", model_provider="openai", temperature=0)

extractor = model.with_structured_output(Complaint)

print("structured extractor ready")


from langchain_core.prompts import ChatPromptTemplate

 

prompt = ChatPromptTemplate.from_messages([

   ("system", "You extract structured complaint data from customer messages. "

              "If a field is not stated, leave it null. Never invent an account number."),

   ("human", "{message}"),

])

 

chain = prompt | extractor    # the pipe / runnable model

print("chain built:", chain)

msg = ("My card ending 8842 was charged twice for the same order and no one is helping. "

      "This is urgent, I want it reversed today!")

 

result = chain.invoke({"message": msg})

print(result)

messages = [

   "Love the new app! Fingerprint login is so smooth.",

   "Why is there a 150 fee on my savings account this month? I was not told.",

   "Home loan EMI failed to auto-debit twice. Account 4471. Please fix before it hurts my score.",

]

 

results = chain.batch([{"message": m} for m in messages])

for r in results:

   print(f"[{r.product:11}] {r.sentiment:8} {r.urgency:6} | {r.issue_summary}")

import pandas as pd

df = pd.DataFrame([r.model_dump() for r in results])

print(df[["product", "sentiment", "urgency", "account_last4"]].to_string(index=False))

