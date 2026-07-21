import time

import pandas as pd
from openai import OpenAI

import os 
from dotenv import load_dotenv
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
from qdrant_client import QdrantClient

from qdrant_client.http.models import Distance, VectorParams

from document import BANK_DOCS

 

client = QdrantClient(":memory:")             # runs entirely in RAM

client.create_collection(

   collection_name="bank_kb",

   vectors_config=VectorParams(size=1536, distance=Distance.COSINE),  # 1536 = text-embedding-3-small

)

print("collection created:", client.collection_exists("bank_kb"))

from langchain_qdrant import QdrantVectorStore

from langchain_openai import OpenAIEmbeddings

 
embeddings = OpenAIEmbeddings(model="text-embedding-3-small")

qstore = QdrantVectorStore(client=client, collection_name="bank_kb", embedding=embeddings)

qstore.add_documents(BANK_DOCS)

print("points in collection:", client.count("bank_kb").count)


for d in qstore.similarity_search("what happens if I lose my card", k=1):

   print(d.metadata["source"], "|", d.page_content[:60])