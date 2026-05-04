"""
Security Keyword Scanner

Scans a project folder for security-relevant keywords and writes the results to a CSV file.

Example:
    python security_scanner.py ./sample_project
"""

from pathlib import Path
import csv
import sys

KEYWORDS = [
    "auth", "token", "password", "secret", "api_key", "session",
    "websocket", "admin", "gateway", "plugin", "upload",
    "exec", "subprocess", "eval"
]

EXTENSIONS = {".py", ".js", ".ts", ".json", ".yml", ".yaml", ".env", ".txt", ".c", ".h"}

def scan_repository(repo_path: Path, output_file: Path) -> int:
    findings = []

    for file_path in repo_path.rglob("*"):
        if not file_path.is_file() or file_path.suffix.lower() not in EXTENSIONS:
            continue

        try:
            lines = file_path.read_text(encoding="utf-8", errors="ignore").splitlines()
        except OSError:
            continue

        for line_number, line in enumerate(lines, start=1):
            lowered = line.lower()
            for keyword in KEYWORDS:
                if keyword in lowered:
                    findings.append({
                        "file": str(file_path),
                        "line": line_number,
                        "keyword": keyword,
                        "content": line.strip()
                    })

    with output_file.open("w", newline="", encoding="utf-8") as csvfile:
        fieldnames = ["file", "line", "keyword", "content"]
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(findings)

    return len(findings)

def main():
    if len(sys.argv) != 2:
        print("Usage: python security_scanner.py /path/to/project")
        sys.exit(1)

    repo_path = Path(sys.argv[1])
    if not repo_path.exists():
        print("Error: folder does not exist.")
        sys.exit(1)

    count = scan_repository(repo_path, Path("security_findings.csv"))
    print(f"Scan complete. {count} findings written to security_findings.csv")

if __name__ == "__main__":
    main()
