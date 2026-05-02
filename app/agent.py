import json
import os
import requests
from openai import AzureOpenAI


# Initialize Azure OpenAI client
client = AzureOpenAI(
    api_key=os.getenv("AZURE_OPENAI_KEY"),
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
    api_version="2024-02-15-preview"
)


def post_pr_comment(message):
    org_url = os.getenv("SYSTEM_COLLECTIONURI")
    project = os.getenv("SYSTEM_TEAMPROJECT")
    repo = os.getenv("BUILD_REPOSITORY_ID")
    pr_id = os.getenv("SYSTEM_PULLREQUEST_PULLREQUESTID")

    if not pr_id:
        print("No PR context found. Skipping comment.")
        return

    url = f"{org_url}{project}/_apis/git/repositories/{repo}/pullRequests/{pr_id}/threads?api-version=7.0"

    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {os.getenv('SYSTEM_ACCESSTOKEN')}"
    }

    data = {
        "comments": [
            {
                "parentCommentId": 0,
                "content": message,
                "commentType": 1
            }
        ]
    }

    response = requests.post(url, json=data, headers=headers)

    print("PR Comment Status:", response.status_code)
    print(response.text)


def analyze():
    # Read scan reports
    semgrep_data = ""
    trivy_data = ""

    if os.path.exists("semgrep.json"):
        with open("semgrep.json") as f:
            semgrep_data = f.read()

    if os.path.exists("trivy.json"):
        with open("trivy.json") as f:
            trivy_data = f.read()

    combined_data = semgrep_data + "\n" + trivy_data

    prompt = f"""
You are a DevSecOps security expert.

Analyze the following vulnerabilities and provide:
- Issue
- Risk (High/Medium/Low)
- Fix
- Secure code example

Data:
{combined_data[:3000]}
"""

    response = client.chat.completions.create(
        model=os.getenv("AZURE_OPENAI_DEPLOYMENT"),
        messages=[{"role": "user", "content": prompt}]
    )

    result = response.choices[0].message.content

    formatted = f"""
### AI Security Report

{result}
"""

    print(formatted)

    # Post comment to PR
    post_pr_comment(formatted)


if __name__ == "__main__":
    analyze()