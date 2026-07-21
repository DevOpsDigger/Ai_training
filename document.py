import time
import pandas as pd
from openai import OpenAI
import os 
from dotenv import load_dotenv
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
from langchain_core.documents import Document

 

BANK_DOCS = [

   Document(page_content=(

       "Zenith Savings Account: minimum monthly average balance is 5,000. "

       "Falling below incurs a 150 non-maintenance fee. Interest is 3.0% p.a."),

       metadata={"source": "savings_policy", "product": "savings", "effective": "2025-04-01"}),

   Document(page_content=(

       "Zenith Salary Account: zero minimum balance while salary is credited monthly. "

       "Free unlimited ATM withdrawals across all banks."),

       metadata={"source": "salary_policy", "product": "savings", "effective": "2025-04-01"}),

   Document(page_content=(

       "Zenith Platinum Credit Card: annual fee 2,999, waived on annual spend above 200,000. "

       "Reward rate is 2 points per 100 spent. APR on revolving balance is 3.4% per month."),

       metadata={"source": "cc_platinum", "product": "credit_card", "effective": "2025-06-01"}),

   Document(page_content=(

       "Zenith Home Loan: interest from 8.6% p.a. floating. Processing fee 0.5% of loan amount. "

       "Maximum tenure 30 years. Prepayment has no charge on floating-rate loans."),

       metadata={"source": "home_loan", "product": "loan", "effective": "2025-05-15"}),

   Document(page_content=(

       "Zenith Personal Loan: interest from 11.5% p.a. Loan amount 50,000 to 2,000,000. "

       "Tenure 12 to 60 months. A 2% foreclosure charge applies after 12 EMIs."),

       metadata={"source": "personal_loan", "product": "loan", "effective": "2025-05-15"}),

   Document(page_content=(

       "Fraud & disputes: report unauthorised transactions within 3 days to limit liability. "

       "Block a lost card instantly via the app or the 24x7 helpline 1800-200-2000."),

       metadata={"source": "fraud_policy", "product": "general", "effective": "2025-01-10"}),

]

print(len(BANK_DOCS), "documents loaded")

from langchain.chat_models import init_chat_model

 

model = init_chat_model("gpt-4o-mini", model_provider="openai", temperature=0)

print(type(model).__name__)


response = model.invoke("In one sentence, what is retrieval-augmented generation?")

print(response.content)

print("response type:", type(response).__name__)

print("tokens:", response.usage_metadata)