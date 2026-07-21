
# BANK_DOCS is our in-memory corpus (from the shared section).

from document import BANK_DOCS

total_chars = sum(len(d.page_content) for d in BANK_DOCS)

print(f"{len(BANK_DOCS)} source docs, {total_chars} characters total")

from langchain_text_splitters import RecursiveCharacterTextSplitter

 

def try_strategy(size, overlap):

   sp = RecursiveCharacterTextSplitter(chunk_size=size, chunk_overlap=overlap)

   chunks = sp.split_documents(BANK_DOCS)

   avg = sum(len(c.page_content) for c in chunks) / len(chunks)

   print(f"size={size:>4} overlap={overlap:>3} -> {len(chunks):>2} chunks, avg {avg:5.1f} chars")

   return chunks

 

small = try_strategy(120, 20)

large = try_strategy(400, 40)


chunks = large   # our chosen strategy

for i, c in enumerate(chunks):

   c.metadata["chunk_id"] = i          # add position; keep original source/product

print("sample metadata:", chunks[0].metadata)


from langchain_chroma import Chroma

from langchain_openai import OpenAIEmbeddings

 

embeddings = OpenAIEmbeddings(model="text-embedding-3-small")

index = Chroma(

   collection_name="rag_kb",

   embedding_function=embeddings,

    persist_directory="./chroma_rag",

)

index.add_documents(chunks)

print("indexed chunks:", index._collection.count())

hit = index.similarity_search("prepayment charge on a housing loan", k=1)[0]

print("source:", hit.metadata["source"], "| product:", hit.metadata["product"])

print(hit.page_content[:70])