import json
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.getenv("AZURE_OPENAI_KEY"),
    base_url=f"{os.getenv('AZURE_OPENAI_ENDPOINT')}openai/deployments/{os.getenv('AZURE_OPENAI_DEPLOYMENT')}"
)

def analyze():
    with open("semgrep.json") as f:
        data = json.load(f)

    prompt = f"""
Analyze vulnerabilities and provide:
- Issue
- Risk
- Fix
- Secure code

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