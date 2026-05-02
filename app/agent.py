import json
import os
import requests
from openai import AzureOpenAI

client = AzureOpenAI(
    api_key=os.getenv("AZURE_OPENAI_KEY"),
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
    api_version="2024-02-15-preview"
)

def post_pr_comment(message):
    pr_id = os.getenv("SYSTEM_PULLREQUEST_PULLREQUESTID")
    if not pr_id:
        print("No PR context found.")
        return

    url = f"{os.getenv('SYSTEM_COLLECTIONURI')}{os.getenv('SYSTEM_TEAMPROJECT')}/_apis/git/repositories/{os.getenv('BUILD_REPOSITORY_ID')}/pullRequests/{pr_id}/threads?api-version=7.0"

    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {os.getenv('SYSTEM_ACCESSTOKEN')}"
    }

    data = {
        "comments": [{
            "parentCommentId": 0,
            "content": message,
            "commentType": 1
        }]
    }

    response = requests.post(url, json=data, headers=headers)
    print("PR Comment Status:", response.status_code)

def analyze():
    semgrep_data = ""
    trivy_data = ""

    if os.path.exists("semgrep.json"):
        semgrep_data = open("semgrep.json").read()

    if os.path.exists("trivy.json"):
        trivy_data = open("trivy.json").read()

    prompt = f"""
You are a DevSecOps security expert.

Analyze vulnerabilities and give:
- Issue
- Risk (High/Medium/Low)
- Fix
- Secure code

Data:
{(semgrep_data + trivy_data)[:3000]}
"""

    response = client.chat.completions.create(
        model=os.getenv("AZURE_OPENAI_DEPLOYMENT"),
        messages=[{"role": "user", "content": prompt}]
    )

    result = response.choices[0].message.content

    final = f"### AI Security Report\n\n{result}"
    print(final)

    post_pr_comment(final)

if __name__ == "__main__":
    analyze()