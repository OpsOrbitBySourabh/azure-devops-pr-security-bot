import json
from typing import Any, Dict, List


def load_semgrep(path: str = "semgrep.json") -> List[Dict[str, Any]]:
    """Load Semgrep JSON and return a compact list of findings."""
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)

        findings: List[Dict[str, Any]] = []
        for result in data.get("results", []):
            findings.append(
                {
                    "file": result.get("path"),
                    "rule": result.get("check_id"),
                    "issue": (result.get("extra") or {}).get("message"),
                    "severity": (result.get("extra") or {}).get("severity"),
                }
            )
        return findings
    except Exception as e:
        return [{"error": str(e)}]


def load_trivy(path: str = "trivy.json") -> List[Dict[str, Any]]:
    """Load Trivy JSON and return a compact list of vulnerabilities (if present)."""
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)

        findings: List[Dict[str, Any]] = []
        for result in data.get("Results", []) or []:
            target = result.get("Target")
            for vuln in result.get("Vulnerabilities", []) or []:
                findings.append(
                    {
                        "target": target,
                        "id": vuln.get("VulnerabilityID"),
                        "pkg": vuln.get("PkgName"),
                        "installed": vuln.get("InstalledVersion"),
                        "fixed": vuln.get("FixedVersion"),
                        "severity": vuln.get("Severity"),
                        "title": vuln.get("Title"),
                    }
                )
        return findings
    except Exception as e:
        return [{"error": str(e)}]
