import json
import os
from openai import AzureOpenAI

client = AzureOpenAI(
    api_key=os.getenv("AZURE_OPENAI_KEY"),
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
    api_version="2024-02-15-preview"
)

def analyze():
    with open("semgrep.json") as f:
        data = json.load(f)

    prompt = f"""
You are a security expert.

For each vulnerability:
- Issue
- Risk level (High/Medium/Low)
- Fix
- Secure code

Return in clean readable format.
"""

Data:
{str(data)[:2000]}
"""

    response = client.chat.completions.create(
        model=os.getenv("AZURE_OPENAI_DEPLOYMENT"),
        messages=[{"role": "user", "content": prompt}]
    )

    print(response.choices[0].message.content)

if __name__ == "__main__":
    analyze()

