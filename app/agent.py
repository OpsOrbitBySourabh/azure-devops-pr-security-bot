import json
import os
import requests
from openai import AzureOpenAI

from app.parser import load_semgrep, load_trivy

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
    semgrep_findings = load_semgrep()
    trivy_findings = load_trivy()

    # Keep prompts small and deterministic for CI.
    context = {
        "semgrep_findings": semgrep_findings[:30],
        "trivy_findings": trivy_findings[:30],
    }

    prompt = (
        "You are a DevSecOps security reviewer.\n\n"
        "Return a concise markdown report with:\n"
        "1) Executive summary (3 bullets)\n"
        "2) Top findings (table: tool, severity, file/target, issue, fix)\n"
        "3) Secure remediation steps (bullets)\n"
        "4) If code changes are required, show minimal safe snippets\n\n"
        "Scan output (JSON, truncated):\n"
        + json.dumps(context)[:6000]
    )

    response = client.chat.completions.create(
        model=os.getenv("AZURE_OPENAI_DEPLOYMENT"),
        messages=[{"role": "user", "content": prompt}]
    )

    result = response.choices[0].message.content

    final = f"### AI Security Report\n\n{result}\n"
    print(final)

    post_pr_comment(final)

if __name__ == "__main__":
    analyze()