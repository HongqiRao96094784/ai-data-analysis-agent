print("First Agent Testing...")
import pandas as pd
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

df = pd.read_csv("data/Iris.csv")

summary = f"""
Dataset Info:
Rows: {df.shape[0]}
Coluumns:{df.shape[1]}

Statistical Summary:
{df.describe()}

Class Distribution:
{df["Species"].value_counts()}
"""

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {
            "role": "system",
            "content": "You are a professional data analyst. Explain results clearly and simply."
        },
        {
            "role": "user",
            "content": summary
        }
    ]
)
print("===== AI Analysis Result =====")
print(response.choices[0].message.content)
