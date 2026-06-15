# Azure DevOps PR Security Bot (Semgrep + Trivy + Azure OpenAI)

An Azure DevOps PR validation pipeline that performs **multi-language security scanning** and posts a **human-friendly AI security review** back to the pull request.

**What you get (recruiter-friendly):**
- Shift-left DevSecOps: automated security review on every PR
- Multi-language SAST via **Semgrep** + repo scanning via **Trivy**
- AI-generated remediation guidance using **Azure OpenAI**
- Results posted directly into the PR as a **comment thread** (fast feedback loop)

> Coverage note: This supports **many languages**, but no tool covers *every* language equally. Semgrep auto-detects supported languages; Trivy inspects common dependency/file formats.

## How it works

```mermaid
flowchart LR
  PR[Pull Request] --> Pipe[Azure DevOps Pipeline]
   Pipe --> S[Semgrep - SAST]
   Pipe --> T[Trivy - FS and deps]
  S --> J1[semgrep.json]
  T --> J2[trivy.json]
  J1 --> AI[Azure OpenAI]
  J2 --> AI
  AI --> C[PR Thread Comment]
```

## Features

- **Multi-language scanning** (Semgrep auto config) across the repository
- **Dependency + filesystem scan** (Trivy)
- **Artifacts**: uploads `semgrep.json` and `trivy.json` to the build as `security-reports`
- **PR feedback**: posts an “AI Security Report” to the PR
- **Safe-by-default**: does not print secrets/tokens in logs

## Repo layout

- `azure-pipelines.yml` — PR validation pipeline (Semgrep + Trivy + AI comment)
- `app/agent.py` — calls Azure OpenAI, formats markdown, posts PR thread via Azure DevOps REST API
- `app/parser.py` — normalizes scan JSON into compact findings
- `vulnerable-code-python/` — intentionally insecure demo code (Python + JS + Java + Go + C# + container files) to generate findings (do not deploy)

## Quick start (Azure DevOps)

### 1) Create a pipeline

1. Azure DevOps → **Pipelines** → **New pipeline**
2. Select your repo
3. Choose **Existing Azure Pipelines YAML file** → `azure-pipelines.yml`
4. Save

### 2) Enable OAuth token access

In the pipeline (or project) settings enable:
- **Allow scripts to access the OAuth token**

This is required for `$(System.AccessToken)` so the bot can post PR comments.

### 3) Configure variables (Azure OpenAI)

Add the following pipeline variables (mark secrets as secret):

- `AZURE_OPENAI_ENDPOINT` (example: `https://<resource>.openai.azure.com/`)
- `AZURE_OPENAI_KEY` (secret)
- `AZURE_OPENAI_DEPLOYMENT` (your model deployment name)

### 4) Create a PR

Open a PR and the pipeline will:
1. Scan repo with Semgrep + Trivy
2. Upload `semgrep.json` + `trivy.json` artifacts
3. Post an **AI Security Report** comment thread to the PR

## What exactly was done (implementation steps)

1. **Integrated scanners**
   - Semgrep: `--config=auto` to support multiple languages
   - Trivy: `trivy fs` for filesystem/dependency scanning
2. **Normalized scan outputs**
   - `app/parser.py` converts raw JSON into a compact list of findings
3. **Generated an AI report**
   - `app/agent.py` sends a bounded prompt (truncated JSON findings) to Azure OpenAI
   - Produces a concise markdown report (summary + top findings + fixes)
4. **Posted results back to the PR**
   - Uses Azure DevOps REST API + `$(System.AccessToken)`
5. **Made outputs auditable**
   - Publishes scan JSON files as build artifacts

## Local run (optional)

This repo is designed for Azure DevOps pipelines, but you can run analysis locally.

1. Install Python dependencies from `requirements.txt`
2. Run Semgrep + Trivy to generate `semgrep.json` and `trivy.json`
3. Set:
   - `AZURE_OPENAI_ENDPOINT`
   - `AZURE_OPENAI_KEY`
   - `AZURE_OPENAI_DEPLOYMENT`
4. Run `python app/agent.py`

> Posting to PR additionally requires `SYSTEM_ACCESSTOKEN` and Azure DevOps PR context.

## Security notes

- Never log `$(System.AccessToken)`.
- AI output is guidance; validate fixes with engineering review.
- The `vulnerable-code-python/` folder is intentionally insecure for demo/testing.

## Suggested next enhancements

- Add **severity gates** (fail build on High/Critical)
- Export results to **SARIF** for code scanning dashboards
- Add custom Semgrep rules for your org standards
