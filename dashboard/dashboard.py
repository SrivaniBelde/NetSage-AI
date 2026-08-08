import pandas as pd
import matplotlib.pyplot as plt
import os

DATASET = "../dataset/cases.csv"
REVIEW = "../dataset/corrected_ai_log.csv"

if not os.path.exists(DATASET):
    print("cases.csv not found")
    exit()

if not os.path.exists(REVIEW):
    print("corrected_ai_log.csv not found")
    exit()

cases = pd.read_csv(DATASET)
review = pd.read_csv(REVIEW)

# -----------------------------
# Create output folder
# -----------------------------
if not os.path.exists("output"):
    os.makedirs("output")

# -----------------------------
# 1. Issue Type Distribution
# -----------------------------
plt.figure(figsize=(8,5))
cases["Concept"].value_counts().plot(kind="bar")
plt.title("Issue Type Distribution")
plt.xlabel("Concept")
plt.ylabel("Number of Cases")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("output/issue_distribution.png")
plt.close()

# -----------------------------
# 2. Severity Distribution
# -----------------------------
plt.figure(figsize=(6,6))
cases["Severity"].value_counts().plot(
    kind="pie",
    autopct="%1.1f%%"
)
plt.ylabel("")
plt.title("Severity Distribution")
plt.tight_layout()
plt.savefig("output/severity_distribution.png")
plt.close()

# -----------------------------
# 3. OSI Layer Distribution
# -----------------------------
plt.figure(figsize=(8,5))
cases["OSI_Layer"].value_counts().plot(kind="bar")
plt.title("OSI Layer Distribution")
plt.xlabel("OSI Layer")
plt.ylabel("Cases")
plt.tight_layout()
plt.savefig("output/osi_distribution.png")
plt.close()

# -----------------------------
# 4. Human Review Status
# -----------------------------
plt.figure(figsize=(6,5))
review["Status"].value_counts().plot(kind="bar")
plt.title("Human Review Status")
plt.xlabel("Status")
plt.ylabel("Cases")
plt.tight_layout()
plt.savefig("output/review_status.png")
plt.close()

# -----------------------------
# 5. AI vs Human Agreement
# -----------------------------
agreement = {
    "Accepted": len(review[review["Status"] == "Accepted"]),
    "Edited": len(review[review["Status"] == "Edited"]),
    "Rejected": len(review[review["Status"] == "Rejected"])
}

plt.figure(figsize=(6,5))
plt.bar(agreement.keys(), agreement.values())
plt.title("AI vs Human Agreement")
plt.ylabel("Cases")
plt.tight_layout()
plt.savefig("output/ai_human_agreement.png")
plt.close()

print("=" * 40)
print("Dashboard Generated Successfully")
print("=" * 40)
print("Generated Charts:")
print("1. issue_distribution.png")
print("2. severity_distribution.png")
print("3. osi_distribution.png")
print("4. review_status.png")
print("5. ai_human_agreement.png")