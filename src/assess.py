import _json
import json

company = input("Company name: ").strip()

print()

def ask_yes_no(question):
    while True:
        answer = input(f"{question} [Y/N]: ").strip().upper()

        if answer == "Y" or answer == "N":
            return answer

        print("Invalid input. Please enter Y or N.")

findings = []

mfa = ask_yes_no("Is MFA required for all users?")

if mfa == "N":
    finding = "HIGH: MFA is not enforced."
    findings.append(finding)
    print(finding)
else:
    print("PASS: MFA is enabled.")

print()


encryption = ask_yes_no("Are company laptops encrypted?")

if encryption == "N":
    finding = "HIGH: Company laptops are not encrypted."
    findings.append(finding)
    print(finding)
else:
    print("PASS: Company laptops are encrypted.")

print()


backups = ask_yes_no("Are backups performed and tested?")

if backups== "N":
    finding = "HIGH: Backups are not performed or tested."
    findings.append(finding)
    print(finding)
else:
    print("PASS: Backups are performed and tested.")

print()


admin = ask_yes_no("Do employees operate without administrator privileges?")

if admin == "N":
    finding = "MEDIUM: Employees have unnecessary administrator privileges."
    findings.append(finding)
    print(finding)
else:
    print("PASS: Employees use standard user accounts.")

print()


guest_wifi = ask_yes_no("Is guest Wi-Fi separated from the business network?")

if guest_wifi == "N":
    finding = "MEDIUM: Guest Wi-Fi is not separated from the business network."
    findings.append(finding)
    print(finding)
else:
    print("PASS: Guest Wi-Fi is isolated.")


print()
print("===== ASSESSMENT SUMMARY =====")
print(f"Total findings: {len(findings)}")

for finding in findings:
    print(f"- {finding}")


high_count = 0
medium_count = 0
low_count = 0

for finding in findings:
    if finding.startswith("HIGH"):
        high_count += 1
    elif finding.startswith("MEDIUM"):
        medium_count += 1
    elif finding.startswith("LOW"):
        low_count += 1


score = 100

score -= high_count * 20
score -= medium_count * 10
score -= low_count * 5

if score < 0:
    score = 0


if score >= 80:
    risk = "LOW"
elif score >= 60:
    risk = "MEDIUM"
elif score >= 40:
    risk = "HIGH"
else:
    risk = "CRITICAL"


print(f"Final score: {score}/100")
print(f"Overall risk: {risk}")

report = {
    "company": company,
    "score": score,
    "risk": risk,
    "total_findings": len(findings),
    "high_findings": high_count,
    "medium_findings": medium_count,
    "low_findings": low_count,
    "findings": findings
}

with open("reports/assessment.json", "w") as file:
    json.dump(report, file, indent=4)

print()
print("Report saved to reports/assessment.json")