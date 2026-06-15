# DevSecOps AI Agent (Azure DevOps PR Security Reviewer)

Automate **security scanning + AI-assisted remediation guidance** for pull requests in Azure DevOps.

This pipeline:
- Runs **Semgrep** (SAST) on code changes
- Runs **Trivy** (dependency / filesystem scan)
- Uses **Azure OpenAI** to generate a concise security report
- Posts the report back to the PR as a **comment thread**

> Note: This supports **many languages** (whatever Semgrep auto-detects + whatever Trivy can inspect), but no tool scans *every* programming language with equal depth.

## Architecture

```mermaid
flowchart LR
  PR[Pull Request] --> ADO[Azure DevOps Pipeline]
  ADO --> S[Semgrep scan]
  ADO --> T[Trivy scan]
  S --> J1[semgrep.json]
  T --> J2[trivy.json]
  J1 --> AI[Azure OpenAI]
  J2 --> AI
  AI --> C[PR Comment Thread]
```

## Repo layout

- `app/agent.py` — builds the AI prompt, calls Azure OpenAI, posts PR comment via Azure DevOps REST API
- `app/parser.py` — normalizes Semgrep/Trivy JSON into compact findings
- `azure-pipelines.yml` — PR pipeline definition
- `vulnerable-code-python/` — intentionally insecure sample code to demonstrate findings (do not deploy)

## Prerequisites

### Azure DevOps

1. **Enable PR validation** using `azure-pipelines.yml`.
2. In the pipeline settings, enable:
   - **Allow scripts to access the OAuth token** (required for `$(System.AccessToken)`)
3. Ensure the build identity has permission to:
   - Read repo
   - Create PR threads/comments via Azure DevOps REST API

### Azure OpenAI

Create an Azure OpenAI resource + a chat model deployment.

Required pipeline variables/secrets:
- `AZURE_OPENAI_ENDPOINT` (e.g. `https://<name>.openai.azure.com/`)
- `AZURE_OPENAI_KEY`
- `AZURE_OPENAI_DEPLOYMENT` (your deployed model name)

## How the pipeline works

On PR creation/update, the pipeline:
1. Installs Python dependencies from `requirements.txt`
2. Installs Trivy
3. Generates scan outputs:
   - `semgrep.json`
   - `trivy.json`
4. Publishes scan outputs as a build artifact (`security-reports`)
5. Runs `python app/agent.py` to:
   - Summarize findings
   - Ask Azure OpenAI for remediation guidance
   - Post a markdown report to the PR

### Multi-language scanning

The default pipeline scans the **repository root** (`.`) so it can cover any languages present in the repo. It also excludes common generated/vendor folders (e.g., `node_modules`, `.terraform`, `venv`) to reduce noise.

## Run locally (optional)

This repo is designed for Azure DevOps pipelines, but you can run the analysis locally.

1. Create a virtualenv
2. Install dependencies from `requirements.txt`
3. Run scans to produce `semgrep.json` and `trivy.json`
4. Set environment variables:
   - `AZURE_OPENAI_ENDPOINT`
   - `AZURE_OPENAI_KEY`
   - `AZURE_OPENAI_DEPLOYMENT`
   - `SYSTEM_ACCESSTOKEN` (only needed if you want to post to ADO)
5. Run:
   - `python app/agent.py`

## Security notes

- Do **not** print or log `$(System.AccessToken)`.
- Treat AI output as guidance; validate fixes with engineering review.
- `vulnerable-code-python/` is intentionally insecure for demo/testing only.

## Extending

- Add severity gates (fail build on High/Critical)
- Convert results into SARIF and publish as code scanning
- Add dependency allowlists / custom Semgrep rules
