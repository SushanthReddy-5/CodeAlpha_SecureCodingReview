# CodeAlpha – Secure Coding Review

## Cyber Security Internship | Task 3

### Project Overview

This project demonstrates a secure coding review of an existing Python-based Web Security Recon Toolkit using Static Application Security Testing (SAST), manual code review, security remediation and functional testing.

## Objectives

- Identify insecure coding practices.
- Perform automated static security analysis.
- Understand CWE-703 security weaknesses.
- Implement secure coding practices.
- Compare before-and-after security assessment results.
- Validate application functionality in a controlled environment.

## Tools and Technologies

- Kali Linux 2026
- Python 3.14.10
- Bandit 1.9.4
- Requests
- Socket
- GitHub

## Identified Security Issues

| Finding | CWE | Severity |
|---|---|---|
| Improper exception handling in endpoint enumeration | CWE-703 | Low |
| Improper exception handling in banner grabbing | CWE-703 | Low |
| Improper exception handling in port scanning | CWE-703 | Low |

## Security Improvements

- Specific exception handling
- URL input validation
- Localhost target restrictions
- Secure resource management
- Explicit error reporting
- Improved security header scoring
- HTTP redirect restrictions
- Reduced network functionality

## Security Assessment Results

| Severity | Before | After |
|---|---:|---:|
| High | 0 | 0 |
| Medium | 0 | 0 |
| Low | 3 | 0 |
| Total | 3 | 0 |

**Reduction in detected Bandit findings: 100%**

## Project Structure

```text
CodeAlpha_SecureCodingReview/
├── README.md
├── .gitignore
├── requirements.txt
├── scanner_original.py
├── scanner_secure.py
├── reports/
│   ├── bandit_before.txt
│   ├── bandit_after.txt
│   └── Security_Assessment_Report.md
└── screenshots/
```

## Installation

```bash
pip install -r requirements.txt
```

## Static Security Analysis

### Before Remediation

```bash
bandit -r scanner_original.py
```

### After Remediation

```bash
bandit -r scanner_secure.py
```

## Functional Testing

Start a local HTTP server in a separate terminal from an empty test directory.

```bash
python3 -m http.server 8080 --bind 127.0.0.1
```

Execute the modified application:

```bash
python3 scanner_secure.py
```

Enter the local test URL:

```text
http://127.0.0.1:8080
```

## Testing Results

- Local HTTP connectivity: PASSED
- Security header detection: PASSED
- Invalid URL rejection: PASSED
- External target restriction: PASSED
- Connection failure handling: PASSED
- Post-remediation static analysis: PASSED

## Assessment Reports

- [Original Bandit Report](reports/bandit_before.txt)
- [Post-Remediation Bandit Report](reports/bandit_after.txt)
- [Complete Security Assessment Report](reports/Security_Assessment_Report.md)

## Skills Demonstrated

- Static Application Security Testing (SAST)
- Application Security
- Secure Coding
- Vulnerability Assessment
- Manual Code Review
- Python Programming
- Security Remediation
- CWE Classification
- Technical Documentation

## Limitations and Disclaimer

This project is intended for educational purposes and authorized local security testing.

Zero Bandit findings do not guarantee complete application security. The modified application intentionally reduces the original reconnaissance functionality and restricts its intended scope to localhost.

## Author

**Lingala Sushanth Reddy**

Cyber Security Intern – CodeAlpha

GitHub: SushanthReddy-5

## Acknowledgment

This project was completed as part of the CodeAlpha Cyber Security Internship Program – Task 3: Secure Coding Review.
