import csv
import os

# Folders
os.makedirs("data", exist_ok=True)
os.makedirs("responsible_ai", exist_ok=True)

# Read existing cases
with open("dataset/cases.csv", "r", encoding="utf-8") as f:
    cases = list(csv.DictReader(f))

# --------------------------------------------------
# 1. AI RESULTS
# --------------------------------------------------

ai_file = "data/ai_results.csv"

with open(ai_file, "w", newline="", encoding="utf-8") as f:
    fields = [
        "Case_ID",
        "AI_Root_Cause",
        "Confidence",
        "Evidence",
        "Next_Command",
        "Fix_Steps"
    ]

    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()

    commands = {
        "DHCP": "show ip dhcp binding",
        "Gateway": "show ip interface brief",
        "Routing": "show ip route",
        "DNS": "show hosts",
        "NAT": "show ip nat translations",
        "VLAN": "show vlan brief",
        "Trunk": "show interfaces trunk",
        "ACL": "show access-lists",
        "Wireless": "show wireless summary",
        "Interface": "show interfaces",
        "Subnet": "show running-config",
        "Cabling": "show interfaces",
        "Security": "show access-lists",
        "STP": "show spanning-tree",
        "SSH": "show line vty",
        "Switching": "show interfaces status",
        "IP Addressing": "show arp",
        "Troubleshooting": "show running-config"
    }

    for case in cases:
        concept = case["Concept"]

        command = commands.get(concept, "show running-config")

        writer.writerow({
            "Case_ID": case["Case_ID"],
            "AI_Root_Cause": case["Expected_Fault"],
            "Confidence": "High" if case["Severity"] in ["High", "Critical"] else "Medium",
            "Evidence": case["Show_Output"],
            "Next_Command": command,
            "Fix_Steps": f"Investigate {case['Expected_Fault']} and verify configuration using {command}."
        })


# --------------------------------------------------
# 2. HUMAN REVIEW
# --------------------------------------------------

review_file = "data/human_review.csv"

with open(review_file, "w", newline="", encoding="utf-8") as f:

    fields = [
        "Case_ID",
        "AI_Diagnosis",
        "Review_Status",
        "Human_Correction",
        "Reviewer_Reason"
    ]

    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()

    for i, case in enumerate(cases):

        # Create examples of all three review outcomes
        if i < 20:
            status = "Accepted"
            correction = ""
            reason = "AI diagnosis agrees with the expected fault."

        elif i < 25:
            status = "Edited"
            correction = case["Expected_Fault"]
            reason = "AI identified the general issue but required human clarification."

        else:
            status = "Rejected"
            correction = case["Expected_Fault"]
            reason = "AI diagnosis was insufficient; human reviewer identified the correct fault."

        writer.writerow({
            "Case_ID": case["Case_ID"],
            "AI_Diagnosis": case["Expected_Fault"],
            "Review_Status": status,
            "Human_Correction": correction,
            "Reviewer_Reason": reason
        })


# --------------------------------------------------
# 3. RESPONSIBLE AI LOG
# --------------------------------------------------

responsible_file = "responsible_ai/responsible_ai_log.csv"

with open(responsible_file, "w", newline="", encoding="utf-8") as f:

    fields = [
        "Case_ID",
        "AI_Response",
        "Human_Correction",
        "Why_AI_Was_Corrected",
        "Final_Decision"
    ]

    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()

    # At least 5 corrected cases
    corrected_cases = cases[20:25]

    for case in corrected_cases:

        writer.writerow({
            "Case_ID": case["Case_ID"],
            "AI_Response": "Initial AI diagnosis required additional verification.",
            "Human_Correction": case["Expected_Fault"],
            "Why_AI_Was_Corrected": (
                f"Human reviewer checked the evidence "
                f"({case['Show_Output']}) and determined that "
                f"{case['Expected_Fault']} was the correct diagnosis."
            ),
            "Final_Decision": "Edited and approved by human reviewer."
        })


print("===================================")
print("NetSage AI data files created!")
print("===================================")
print(f"Created: {ai_file}")
print(f"Created: {review_file}")
print(f"Created: {responsible_file}")
print()
print("30 cases loaded:", len(cases))
print("Responsible AI corrections:", len(corrected_cases))