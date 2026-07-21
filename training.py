import time
import pandas as pd
from openai import OpenAI
import os 
from dotenv import load_dotenv
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


from langchain.chat_models import init_chat_model

 

model = init_chat_model("gpt-4o-mini", model_provider="openai", temperature=0)

print(type(model).__name__)

response = model.invoke("In one sentence, what is retrieval-augmented generation?")

print(response.content)

print("response type:", type(response).__name__)

print("tokens:", response.usage_metadata)

for temp in (0.0, 1.0):

   m = init_chat_model("gpt-4o-mini", model_provider="openai", temperature=temp)

   print(f"temp={temp}:", m.invoke("Give a 3-word tagline for a bank.").content)