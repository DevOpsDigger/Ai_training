
import os, getpass

if not os.environ.get("OPENAI_API_KEY"):

   os.environ["OPENAI_API_KEY"] = getpass.getpass("Paste your OpenAI API key: ")
 

print("Key loaded:", os.environ["OPENAI_API_KEY"][:7] + "..." )

from langchain.chat_models import init_chat_model

 

model = init_chat_model("gpt-4o-mini", model_provider="openai", temperature=0)

print(model.invoke("Reply with exactly: setup ok").content)

 