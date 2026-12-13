# Secure Coding Review – Security Assessment Report

## CodeAlpha Cyber Security Internship – Task 3

**Author:** Lingala Sushanth Reddy  
**Organization:** CodeAlpha  
**Project:** Secure Coding Review  
**Assessment Date:** 13 December 2026  
**Operating System:** Kali Linux 2026  
**Assessment Type:** Static Application Security Testing (SAST) and Manual Code Review

---

## 1. Executive Summary

This project focuses on identifying and remediating security weaknesses in an existing Python-based Web Security Recon Toolkit.

The application was assessed using automated static analysis, manual source code inspection and controlled functional testing.

The initial Bandit assessment identified three low-severity findings with high confidence, associated with improper exception handling (CWE-703).

Following security remediation, the second Bandit assessment reported zero findings, representing a 100% reduction in detected issues.

---

## 2. Project Objectives

- Identify insecure coding practices.
- Perform Static Application Security Testing (SAST).
- Understand security weaknesses and their impact.
- Implement secure coding practices.
- Improve exception handling and input validation.
- Compare security assessment results before and after remediation.
- Validate application functionality in a controlled environment.

---

## 3. Tools and Technologies

| Tool | Purpose |
|---|---|
| Kali Linux | Development and testing environment |
| Python 3.14.10 | Application programming language |
| Bandit 1.9.4 | Static Application Security Testing |
| Requests | HTTP communication |
| Socket | Network connectivity |
| Mousepad | Source code editing |
| GitHub | Source code management |
| Python HTTP Server | Controlled functional testing |

---

## 4. Assessment Scope

The original application contained the following functionality:

- HTTP response analysis
- Security header detection
- Security posture scoring
- Endpoint enumeration
- Common port scanning
- Banner grabbing
- Technology fingerprinting

### Files Assessed

- `scanner_original.py`
- `scanner_secure.py`

All dynamic testing of the modified application was performed within a controlled localhost environment.

---

## 5. Assessment Methodology

The secure coding review followed these phases:

1. Application selection and source code recovery.
2. Preservation of the original source code.
3. Automated static security analysis.
4. Manual source code inspection.
5. Identification of security weaknesses.
6. Security remediation.
7. Post-remediation static analysis.
8. Functional and input validation testing.
9. Documentation of results.

---

## 6. Initial Static Security Analysis

The original application was analyzed using Bandit.

### Command Used

```bash
bandit -r scanner_original.py
```

### Initial Assessment Results

| Parameter | Result |
|---|---|
| Lines of code scanned | 66 |
| High-severity findings | 0 |
| Medium-severity findings | 0 |
| Low-severity findings | 3 |
| Total findings | 3 |
| Confidence | High |
| Bandit Test ID | B110 |
| CWE Classification | CWE-703 |

### Report Generation

```bash
bandit -r scanner_original.py -f txt -o bandit_before.txt
```

The original assessment report is available in `reports/bandit_before.txt`.

---

## 7. Identified Security Weaknesses

### Finding 1: Improper Exception Handling in Endpoint Enumeration

- **Finding ID:** SEC-01
- **Bandit ID:** B110
- **CWE:** CWE-703
- **Severity:** Low
- **Confidence:** High
- **Location:** Line 65

The application silently ignored exceptions occurring during HTTP requests.

**Impact:** Request failures could remain undetected, resulting in incomplete or misleading assessment results.

### Finding 2: Improper Exception Handling in Banner Grabbing

- **Finding ID:** SEC-02
- **Bandit ID:** B110
- **CWE:** CWE-703
- **Severity:** Low
- **Confidence:** High
- **Location:** Line 92

Exceptions occurring during banner retrieval and decoding were silently ignored.

**Impact:** Network communication and decoding failures could remain unnoticed.

### Finding 3: Improper Exception Handling in Port Scanning

- **Finding ID:** SEC-03
- **Bandit ID:** B110
- **CWE:** CWE-703
- **Severity:** Low
- **Confidence:** High
- **Location:** Line 97

Socket-related exceptions were suppressed without appropriate error reporting.

**Impact:** Network failures could produce incomplete results and make troubleshooting difficult.

---

## 8. Understanding CWE-703

CWE-703 refers to improper checking or handling of exceptional conditions.

### Insecure Coding Pattern

```python
try:
    operation()
except:
    pass
```

This pattern suppresses exceptions without notifying the user or recording the failure.

### Secure Coding Pattern

```python
try:
    operation()
except ValueError as e:
    print(f"[ERROR] {e}")
```

Specific exception handling improves error visibility, reliability and maintainability.

---

## 9. Manual Code Review

Additional weaknesses and design limitations were identified through manual inspection.

| Finding | Potential Impact |
|---|---|
| Insufficient URL validation | Invalid or unintended input |
| Broad exception handling | Unexpected failures may be obscured |
| Improper resource management | Potential socket resource leakage |
| Misleading security scoring | Inaccurate interpretation of security posture |
| Unrestricted target selection | Potential unauthorized network activity |
| Automatic HTTP redirects | Requests may reach unintended destinations |
| Basic hostname parsing | Incorrect handling of certain URL formats |

These observations were identified manually and are separate from the three automated Bandit findings.

---

## 10. Security Remediation

The following security improvements were implemented:

### 10.1 Specific Exception Handling

Replaced broad and silent exception handling with specific exception handling and explicit error messages.

### 10.2 Input Validation

Implemented URL validation using Python's `urllib.parse` module.

Only HTTP and HTTPS schemes are accepted. URLs containing embedded credentials are rejected.

### 10.3 Target Restrictions

Restricted accepted target hostnames to:

- localhost
- 127.0.0.1

This limits the intended application scope to local laboratory testing.

### 10.4 Secure Resource Management

Implemented context managers to ensure HTTP and socket resources are released appropriately.

### 10.5 Improved Security Scoring

Replaced the original security score with a header presence score.

The presence of Server and X-Powered-By headers no longer increases the score.

### 10.6 Redirect Restrictions

Disabled automatic HTTP redirects to reduce unintended network requests.

### 10.7 Reduced Network Functionality

Replaced endpoint enumeration, multi-port scanning and banner grabbing with a restricted local service connectivity check.

---

## 11. Post-Remediation Static Analysis

The modified application was analyzed again using Bandit.

### Command Used

```bash
bandit -r scanner_secure.py
```

### Assessment Result

```text
No issues identified.
```

### Report Generation

```bash
bandit -r scanner_secure.py -f txt -o bandit_after.txt
```

The post-remediation assessment report is available in `reports/bandit_after.txt`.

---

## 12. Before and After Comparison

| Assessment Metric | Before | After |
|---|---:|---:|
| Lines of code scanned | 66 | 68 |
| High-severity findings | 0 | 0 |
| Medium-severity findings | 0 | 0 |
| Low-severity findings | 3 | 0 |
| Total findings | 3 | 0 |
| Lines excluded | 0 | 0 |
| Detected findings reduction | - | 100% |

All three original B110 findings were eliminated from the modified application.

---

## 13. Functional Testing

A local HTTP server was configured for controlled application testing.

```bash
python3 -m http.server 8080 --bind 127.0.0.1
```

The modified application was executed using:

```bash
python3 scanner_secure.py
```

### Test 1: Valid Local URL

**Input:**

```text
http://127.0.0.1:8080
```

**Observed Result:**

- HTTP status code: 200
- Missing X-Frame-Options detected
- Missing Content-Security-Policy detected
- Missing Strict-Transport-Security detected
- Server header disclosure detected
- Header presence score: 0/8
- Local service reachable on port 8080

**Status:** PASSED

### Test 2: Invalid URL

**Input:**

```text
invalid-url
```

**Observed Result:**

```text
[ERROR] Use a valid HTTP or HTTPS URL.
```

**Status:** PASSED

### Test 3: External Target Restriction

**Input:**

```text
https://example.com
```

**Observed Result:**

```text
[ERROR] Only local lab targets are permitted.
```

**Status:** PASSED

### Test 4: Server Unavailable

The local HTTP server was stopped before executing the application.

**Observed Result:** The application reported a connection refused error and handled the failure without crashing.

**Status:** PASSED

---

## 14. Final Testing Summary

| Test Case | Status |
|---|---|
| Valid local HTTP connection | PASSED |
| Security header detection | PASSED |
| Local service connectivity | PASSED |
| Invalid URL rejection | PASSED |
| External target rejection | PASSED |
| Connection failure handling | PASSED |
| Post-remediation Bandit analysis | PASSED |

---

## 15. Limitations

- Bandit does not detect every possible security vulnerability.
- Zero static analysis findings do not guarantee complete application security.
- The modified application intentionally provides reduced reconnaissance functionality.
- Security header presence does not guarantee correct header configuration.
- HSTS is applicable to HTTPS connections.
- Functional testing was limited to the local laboratory environment.
- Comprehensive dependency analysis and automated unit testing were outside the assessment scope.

---

## 16. Future Recommendations

- Implement structured application logging.
- Conduct dependency vulnerability assessments.
- Introduce automated unit and integration testing.
- Improve URL parsing and validation.
- Evaluate security header values rather than only their presence.
- Integrate static security analysis into a CI/CD pipeline.
- Conduct periodic secure coding reviews.

---

## 17. Conclusion

The secure coding review successfully demonstrated the identification, analysis and remediation of insecure Python coding practices.

The initial static analysis identified three low-severity findings associated with improper exception handling. Following remediation, the modified application reported zero Bandit findings.

Functional testing also confirmed successful local connectivity, input validation, target restriction and graceful error handling.

This project provided practical experience in:

- Static Application Security Testing
- Secure coding practices
- Source code review
- Vulnerability remediation
- CWE classification
- Security assessment documentation
- Application security testing

The project demonstrates the importance of incorporating security throughout the Software Development Life Cycle (SDLC).

---

## 18. References

- Bandit Documentation: https://bandit.readthedocs.io/
- MITRE CWE-703: https://cwe.mitre.org/data/definitions/703.html
- OWASP: https://owasp.org/
- Python Documentation: https://docs.python.org/3/
- Original Project: https://github.com/SushanthReddy-5/web-security-recon-toolkit

---

**Developed by:** Lingala Sushanth Reddy

**CodeAlpha Cyber Security Internship – Task 3**
