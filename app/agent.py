import json
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.getenv("AZURE_OPENAI_KEY"),
    base_url=os.getenv("AZURE_OPENAI_ENDPOINT")
)

def load_report(file):
    if not os.path.exists(file):
        return {}
    with open(file) as f:
        return json.load(f)

def analyze():
    semgrep = load_report("semgrep.json")
    trivy = load_report("trivy.json")

    findings = str(semgrep)[:3000]

    prompt = f"""
You are a security expert.

Analyze the vulnerabilities below and provide:
1. Issue
2. Risk
3. Fix
4. Secure code example

Data:
{findings}
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    result = response.choices[0].message.content
    print(result)

    return result

if __name__ == "__main__":
    analyze()