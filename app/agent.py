import os
from openai import OpenAI
from parser import load_semgrep

client = OpenAI(
    api_key=os.getenv("AZURE_OPENAI_KEY"),
    base_url=os.getenv("AZURE_OPENAI_ENDPOINT")
)

def generate_fix(findings):
    prompt = f'''
Analyze vulnerabilities:
{findings}
Explain risk and give fix with code.
'''
    response = client.chat.completions.create(
        model="sec-agent-model",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content

def main():
    findings = load_semgrep()
    if not findings:
        print("No issues found")
        return
    ai_response = generate_fix(findings)
    print(ai_response)

if __name__ == "__main__":
    main()
