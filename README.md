# Security Keyword Scanner

A simple Python security review tool that scans source code for security-related keywords and exports findings to a CSV file.

## Why I Built This

This project demonstrates basic cybersecurity awareness, file scanning, Python scripting, and reporting. It can be used during code inspection or attack surface mapping to identify areas that may need deeper review.

## Features

- Recursively scans project folders
- Searches for security-related keywords
- Supports Python, JavaScript, TypeScript, JSON, YAML, C, header files, env files, and text files
- Exports results to `security_findings.csv`
- Includes a sample project for testing

## Technologies Used

- Python
- CSV
- File system traversal
- Basic security analysis

## How to Run

```bash
python security_scanner.py ./sample_project
```

## Example Output

```text
Scan complete. 3 findings written to security_findings.csv
```

## Skills Demonstrated

- Python scripting
- Cybersecurity basics
- Static code review concepts
- CSV reporting
- Automation
