# Small Business Security Assessment

A Python-based cybersecurity assessment tool designed to identify common security weaknesses in small business environments.

The tool asks a series of security questions, identifies potential security findings, assigns severity levels, calculates a security score, determines an overall risk level, and saves the assessment results to a structured JSON report.

## Current Features

* Validates Y/N user input
* Checks five basic security controls
* Identifies security findings
* Classifies findings by severity
* Stores findings for reporting
* Counts HIGH, MEDIUM, and LOW findings
* Calculates a security score from 0 to 100
* Assigns an overall risk level
* Collects the company name
* Generates a structured JSON assessment report

## Security Checks

The current version checks whether:

1. Multi-factor authentication is required for all users
2. Company laptops are encrypted
3. Backups are performed and tested
4. Employees operate without unnecessary administrator privileges
5. Guest Wi-Fi is separated from the business network

## How It Works

The assessment follows this basic workflow:

```text
Company Information
        |
        v
Security Questionnaire
        |
        v
Input Validation
        |
        v
Security Checks
        |
        v
Findings
        |
        v
Severity Classification
        |
        v
Security Score
        |
        v
Overall Risk
        |
        v
JSON Report
```

## Scoring

The assessment begins with a security score of 100.

Points are deducted based on the severity of each finding:

* HIGH finding: -20 points
* MEDIUM finding: -10 points
* LOW finding: -5 points

The minimum possible score is 0.

### Risk Levels

| Score  | Risk Level |
| ------ | ---------- |
| 80-100 | LOW        |
| 60-79  | MEDIUM     |
| 40-59  | HIGH       |
| 0-39   | CRITICAL   |

The current scoring system is a project-specific model designed for learning and development. It is not an official cybersecurity framework or compliance score.

## Example Assessment

```text
Company name: Example Company

Is MFA required for all users? [Y/N]: Y
PASS: MFA is enabled.

Are company laptops encrypted? [Y/N]: N
HIGH: Company laptops are not encrypted.

Are backups performed and tested? [Y/N]: N
HIGH: Backups are not performed or tested.

Do employees operate without administrator privileges? [Y/N]: Y
PASS: Employees use standard user accounts.

Is guest Wi-Fi separated from the business network? [Y/N]: N
MEDIUM: Guest Wi-Fi is not separated from the business network.

===== ASSESSMENT SUMMARY =====
Total findings: 3

- HIGH: Company laptops are not encrypted.
- HIGH: Backups are not performed or tested.
- MEDIUM: Guest Wi-Fi is not separated from the business network.

Final score: 50/100
Overall risk: HIGH
```

## Input Validation

The program accepts `Y` or `N` responses.

Lowercase responses are automatically converted to uppercase.

Invalid responses are rejected.

Example:

```text
Is MFA required for all users? [Y/N]: maybe
Invalid input. Please enter Y or N.

Is MFA required for all users? [Y/N]: 3
Invalid input. Please enter Y or N.

Is MFA required for all users? [Y/N]: y
PASS: MFA is enabled.
```

## JSON Reporting

Assessment results are saved as structured JSON data.

Current report location:

```text
reports/assessment.json
```

Example report:

```json
{
    "company": "Example Company",
    "score": 50,
    "risk": "HIGH",
    "total_findings": 3,
    "high_findings": 2,
    "medium_findings": 1,
    "low_findings": 0,
    "findings": [
        "HIGH: Company laptops are not encrypted.",
        "HIGH: Backups are not performed or tested.",
        "MEDIUM: Guest Wi-Fi is not separated from the business network."
    ]
}
```

The JSON output can later be used to build PDF reports, dashboards, historical assessments, and automated remediation recommendations.

## Project Structure

```text
small-business-security-assessment/
├── .gitignore
├── README.md
├── reports/
│   └── assessment.json
└── src/
    └── assess.py
```

## Requirements

The current version only requires Python 3.

Check your Python version:

```bash
python3 --version
```

## Running the Program

Clone the repository:

```bash
git clone https://github.com/FOOGLE-ETH/small-business-security-assessment.git
```

Enter the project directory:

```bash
cd small-business-security-assessment
```

Run the assessment:

```bash
python3 src/assess.py
```

Follow the prompts in the terminal.

After the assessment finishes, the JSON report will be saved inside the `reports` directory.

## Validate a JSON Report

Python can be used to verify that the generated report contains valid JSON.

```bash
python3 -m json.tool reports/assessment.json
```

If the report is valid, Python will display the formatted JSON contents.

## Project Goals

This project is being developed as a hands-on cybersecurity learning project focused on:

* Python automation
* Security assessments
* Risk identification
* Security control evaluation
* Security reporting
* Small business cybersecurity
* Identity and access security
* Endpoint security
* Network security
* Cloud security

The goal is to build the project in stages while developing both technical cybersecurity skills and an understanding of how security findings can be communicated to a business.

## Roadmap

### Version 1

* [x] Build Python assessment questionnaire
* [x] Add Y/N input validation
* [x] Add five basic security controls
* [x] Store security findings
* [x] Classify findings by severity
* [x] Calculate security score
* [x] Determine overall risk
* [x] Generate JSON reports

### Version 2

* [ ] Generate unique report files for each company
* [ ] Add assessment timestamps
* [ ] Add more security controls
* [ ] Add detailed remediation recommendations
* [ ] Improve risk scoring
* [ ] Separate assessment checks into Python modules

### Version 3

* [ ] Add Windows endpoint security checks
* [ ] Add identity and access management checks
* [ ] Add backup and recovery checks
* [ ] Add network security checks
* [ ] Add email security checks
* [ ] Add cloud security checks

### Version 4

* [ ] Generate professional PDF assessment reports
* [ ] Add an executive summary
* [ ] Add prioritized remediation plans
* [ ] Add assessment history
* [ ] Compare security scores over time

### Future Development

* [ ] Web dashboard
* [ ] Automated technical security checks
* [ ] AWS security assessment capabilities
* [ ] Microsoft 365 security checks
* [ ] Microsoft Entra ID security checks
* [ ] Security framework mapping
* [ ] NIST Cybersecurity Framework alignment
* [ ] CIS Controls alignment
* [ ] Automated evidence collection
* [ ] AI-assisted executive summaries

## Future Lab Integration

Future versions of the project may include a simulated small business environment for testing and validating security recommendations.

Planned areas include:

```text
Small Business Security Lab
        |
        +-- Windows Endpoints
        |
        +-- Identity and Access
        |
        +-- Network Segmentation
        |
        +-- Backups
        |
        +-- Microsoft 365
        |
        +-- AWS
        |
        +-- Logging and Monitoring
```

This will allow security findings to be tested in a controlled lab before recommendations are documented.

## Security and Privacy

This repository uses sample assessment data for development and testing.

Real company credentials, passwords, internal IP addresses, customer information, confidential documents, or other sensitive information should never be committed to a public repository.

Security testing should only be performed on systems that you own or have clear authorization to assess.

## Disclaimer

This project is currently an educational cybersecurity tool.

It is not a replacement for a professional penetration test, compliance audit, legal review, or formal security risk assessment.

The scoring model and recommendations will continue to improve as the project develops.

## Author

Built as a hands-on cybersecurity and Python project focused on practical small business security assessment and security automation.
