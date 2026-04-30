import json

def load_semgrep():
    try:
        with open("semgrep.json") as f:
            data = json.load(f)
            findings = []
            for result in data.get("results", []):
                findings.append({
                    "file": result.get("path"),
                    "issue": result.get("extra", {}).get("message"),
                    "severity": result.get("extra", {}).get("severity")
                })
            return findings
    except Exception as e:
        return [{"error": str(e)}]
