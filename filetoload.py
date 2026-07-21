policy_text = """Zenith Bank Savings Policy

 

1. Eligibility. Any resident individual above 18 may open a Zenith Savings Account.

2. Minimum Balance. A monthly average balance of 5,000 must be maintained. Accounts

  falling below this incur a non-maintenance fee of 150 for that month.

3. Interest. Interest is calculated on daily closing balance at 3.0% per annum and

  credited quarterly.

4. Withdrawals. Up to 5 free ATM withdrawals per month at other banks; thereafter 20

  per transaction.

5. Closure. Accounts may be closed anytime; balances are paid by cheque or transfer.

"""

 

with open("savings_policy.txt", "w") as f:

   f.write(policy_text)

print("wrote savings_policy.txt")


from langchain_community.document_loaders import TextLoader

 

docs = TextLoader("savings_policy.txt").load()

print("loaded", len(docs), "document,", len(docs[0].page_content), "chars")


from langchain_text_splitters import RecursiveCharacterTextSplitter

 

splitter = RecursiveCharacterTextSplitter(chunk_size=200, chunk_overlap=40)

chunks = splitter.split_documents(docs)

print("produced", len(chunks), "chunks")


for i, c in enumerate(chunks):

   print(f"--- chunk {i} ({len(c.page_content)} chars) ---")

print(c.page_content[:90].replace(chr(10), " "))

