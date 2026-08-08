import pandas as pd


class DiagnosisEngine:

    def __init__(self, dataset_path):
        self.dataset_path = dataset_path
        self.df = pd.read_csv(dataset_path)

    def diagnose(self, symptom):

        symptom_lower = symptom.lower()

        # ---------------------------------------------
        # Find best matching case
        # ---------------------------------------------

        best_case = None
        best_score = 0

        for _, case in self.df.iterrows():

            case_symptom = str(case["Symptom"]).lower()
            score = 0

            # Compare words from the symptom
            for word in symptom_lower.split():

                if len(word) > 2 and word in case_symptom:
                    score += 1

            if score > best_score:
                best_score = score
                best_case = case

        # ---------------------------------------------
        # If no good match
        # ---------------------------------------------

        if best_case is None:

            return {
                "Root Cause": "Insufficient evidence",
                "Confidence": "Low",
                "Evidence": "No closely matching case found.",
                "Next Command": "show running-config",
                "Fix Steps": (
                    "Collect additional show-command output "
                    "before applying a configuration change."
                )
            }

        # ---------------------------------------------
        # Determine confidence
        # ---------------------------------------------

        if best_score >= 3:
            confidence = "High"
        elif best_score >= 1:
            confidence = "Medium"
        else:
            confidence = "Low"

        # ---------------------------------------------
        # Next command based on concept
        # ---------------------------------------------

        concept = str(best_case["Concept"])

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

        next_command = commands.get(
            concept,
            "show running-config"
        )

        # ---------------------------------------------
        # Evidence
        # ---------------------------------------------

        evidence = str(best_case["Show_Output"])

        # ---------------------------------------------
        # Fix steps
        # ---------------------------------------------

        fix_steps = (
            f"Investigate the likely fault: "
            f"{best_case['Expected_Fault']}. "
            f"Run {next_command}, verify the configuration, "
            f"apply the appropriate correction, and retest "
            f"connectivity."
        )

        # ---------------------------------------------
        # Final diagnosis
        # ---------------------------------------------

        return {

            "Root Cause": str(
                best_case["Expected_Fault"]
            ),

            "Confidence": confidence,

            "Evidence": evidence,

            "Next Command": next_command,

            "Fix Steps": fix_steps,

            "OSI Layer": str(
                best_case["OSI_Layer"]
            ),

            "Concept": concept,

            "Severity": str(
                best_case["Severity"]
            ),

            "Case ID": str(
                best_case["Case_ID"]
            )
        }