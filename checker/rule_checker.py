import re


# ============================================================
# NETSAGE AI - DETERMINISTIC RULE CHECKER
# ============================================================

class NetworkRuleChecker:

    def __init__(self):
        self.results = []

    # --------------------------------------------------------
    # 1. DUPLICATE IP CHECK
    # --------------------------------------------------------

    def check_duplicate_ip(self, ip_addresses):

        seen = set()
        duplicates = []

        for ip in ip_addresses:

            if ip in seen:
                duplicates.append(ip)
            else:
                seen.add(ip)

        if duplicates:

            return {
                "check": "Duplicate IP",
                "status": "FAIL",
                "evidence": (
                    f"Duplicate IP address detected: {duplicates}"
                )
            }

        return {
            "check": "Duplicate IP",
            "status": "PASS",
            "evidence": "No duplicate IP addresses detected."
        }

    # --------------------------------------------------------
    # 2. SUBNET MASK CHECK
    # --------------------------------------------------------

    def check_subnet_mask(
        self,
        ip,
        subnet_mask,
        expected_mask
    ):

        if subnet_mask != expected_mask:

            return {
                "check": "Subnet Mask",
                "status": "FAIL",
                "evidence": (
                    f"IP {ip} has subnet mask "
                    f"{subnet_mask}, but expected "
                    f"{expected_mask}."
                )
            }

        return {
            "check": "Subnet Mask",
            "status": "PASS",
            "evidence": (
                f"Subnet mask {subnet_mask} is correct."
            )
        }

    # --------------------------------------------------------
    # 3. GATEWAY CHECK
    # --------------------------------------------------------

    def check_gateway(
        self,
        client_gateway,
        expected_gateway
    ):

        if client_gateway != expected_gateway:

            return {
                "check": "Gateway",
                "status": "FAIL",
                "evidence": (
                    f"Client gateway is {client_gateway}, "
                    f"but expected gateway is "
                    f"{expected_gateway}."
                )
            }

        return {
            "check": "Gateway",
            "status": "PASS",
            "evidence": (
                f"Gateway {client_gateway} is "
                f"correctly configured."
            )
        }

    # --------------------------------------------------------
    # 4. INTERFACE STATUS CHECK
    # --------------------------------------------------------

    def check_interface(self, interface_output):

        output = interface_output.lower()

        if "administratively down" in output:

            return {
                "check": "Interface Status",
                "status": "FAIL",
                "evidence": (
                    "Interface is administratively down."
                )
            }

        if "down" in output:

            return {
                "check": "Interface Status",
                "status": "FAIL",
                "evidence": (
                    "Interface appears to be down."
                )
            }

        return {
            "check": "Interface Status",
            "status": "PASS",
            "evidence": (
                "Interface appears to be operational."
            )
        }

    # --------------------------------------------------------
    # 5. VLAN CHECK
    # --------------------------------------------------------

    def check_vlan(self, vlan_id, vlan_output):

        pattern = rf"\b{re.escape(str(vlan_id))}\b"

        if not re.search(pattern, vlan_output):

            return {
                "check": "VLAN",
                "status": "FAIL",
                "evidence": (
                    f"VLAN {vlan_id} was not found "
                    f"in VLAN configuration."
                )
            }

        return {
            "check": "VLAN",
            "status": "PASS",
            "evidence": (
                f"VLAN {vlan_id} exists."
            )
        }

    # --------------------------------------------------------
    # 6. ROUTE CHECK
    # --------------------------------------------------------

    def check_route(
        self,
        destination,
        routing_table
    ):

        if destination not in routing_table:

            return {
                "check": "Route",
                "status": "FAIL",
                "evidence": (
                    f"No route found for "
                    f"destination {destination}."
                )
            }

        return {
            "check": "Route",
            "status": "PASS",
            "evidence": (
                f"Route to {destination} exists."
            )
        }

    # --------------------------------------------------------
    # RUN SAMPLE TESTS
    # --------------------------------------------------------

    def run_all_checks(self):

        self.results = []

        # Duplicate IP
        self.results.append(
            self.check_duplicate_ip(
                [
                    "192.168.1.10",
                    "192.168.1.11",
                    "192.168.1.10"
                ]
            )
        )

        # Wrong subnet mask
        self.results.append(
            self.check_subnet_mask(
                "192.168.1.20",
                "255.255.0.0",
                "255.255.255.0"
            )
        )

        # Gateway mismatch
        self.results.append(
            self.check_gateway(
                "192.168.2.1",
                "192.168.1.1"
            )
        )

        # Interface down
        self.results.append(
            self.check_interface(
                "GigabitEthernet0/1 "
                "is administratively down"
            )
        )

        # Missing VLAN
        self.results.append(
            self.check_vlan(
                30,
                """
                VLAN Name                 Status

                10 STUDENTS               active
                20 FACULTY                active
                """
            )
        )

        # Missing route
        self.results.append(
            self.check_route(
                "10.0.30.0",
                """
                C 10.0.10.0/24 is directly connected
                C 10.0.20.0/24 is directly connected
                """
            )
        )

        return self.results


# ============================================================
# FLASK COMPATIBILITY FUNCTION
# ============================================================

def rule_check(symptom):

    symptom_lower = symptom.lower()

    results = []

    # --------------------------------------------------------
    # DHCP
    # --------------------------------------------------------

    if (
        "dhcp" in symptom_lower
        or "ip address" in symptom_lower
        or "apipa" in symptom_lower
    ):

        results.append({
            "check": "DHCP",
            "status": "WARNING",
            "evidence": (
                "Verify DHCP server, DHCP pool, "
                "and client IP configuration."
            )
        })

    # --------------------------------------------------------
    # GATEWAY
    # --------------------------------------------------------

    if "gateway" in symptom_lower:

        results.append({
            "check": "Gateway",
            "status": "WARNING",
            "evidence": (
                "Verify the client's default gateway."
            )
        })

    # --------------------------------------------------------
    # ROUTING
    # --------------------------------------------------------

    if (
        "route" in symptom_lower
        or "routing" in symptom_lower
        or "vlan" in symptom_lower
        or "server" in symptom_lower
    ):

        results.append({
            "check": "Routing",
            "status": "WARNING",
            "evidence": (
                "Verify the routing table and "
                "inter-VLAN routing configuration."
            )
        })

    # --------------------------------------------------------
    # DNS
    # --------------------------------------------------------

    if (
        "dns" in symptom_lower
        or "hostname" in symptom_lower
        or "browse" in symptom_lower
        or "website" in symptom_lower
    ):

        results.append({
            "check": "DNS",
            "status": "WARNING",
            "evidence": (
                "Verify DNS server configuration "
                "and name resolution."
            )
        })

    # --------------------------------------------------------
    # NAT
    # --------------------------------------------------------

    if (
        "internet" in symptom_lower
        or "nat" in symptom_lower
        or "external" in symptom_lower
    ):

        results.append({
            "check": "NAT",
            "status": "WARNING",
            "evidence": (
                "Verify NAT translations, "
                "NAT ACL and NAT configuration."
            )
        })

    # --------------------------------------------------------
    # ACL
    # --------------------------------------------------------

    if (
        "access" in symptom_lower
        or "acl" in symptom_lower
        or "blocked" in symptom_lower
        or "blocking" in symptom_lower
    ):

        results.append({
            "check": "ACL",
            "status": "WARNING",
            "evidence": (
                "Verify access-control lists "
                "for blocked traffic."
            )
        })

    # --------------------------------------------------------
    # VLAN
    # --------------------------------------------------------

    if "vlan" in symptom_lower:

        results.append({
            "check": "VLAN",
            "status": "WARNING",
            "evidence": (
                "Verify VLAN existence, "
                "VLAN assignment and trunk configuration."
            )
        })

    # --------------------------------------------------------
    # INTERFACE
    # --------------------------------------------------------

    if (
        "interface" in symptom_lower
        or "port" in symptom_lower
        or "flapping" in symptom_lower
        or "led" in symptom_lower
    ):

        results.append({
            "check": "Interface",
            "status": "WARNING",
            "evidence": (
                "Verify interface status, "
                "cabling and physical connectivity."
            )
        })

    # --------------------------------------------------------
    # SSH
    # --------------------------------------------------------

    if "ssh" in symptom_lower:

        results.append({
            "check": "SSH",
            "status": "WARNING",
            "evidence": (
                "Verify VTY configuration, "
                "SSH settings and authentication."
            )
        })

    # --------------------------------------------------------
    # WIRELESS
    # --------------------------------------------------------

    if (
        "wireless" in symptom_lower
        or "wifi" in symptom_lower
        or "wi-fi" in symptom_lower
    ):

        results.append({
            "check": "Wireless",
            "status": "WARNING",
            "evidence": (
                "Verify SSID, wireless VLAN mapping "
                "and client connectivity."
            )
        })

    # --------------------------------------------------------
    # DEFAULT CHECK
    # --------------------------------------------------------

    if not results:

        results.append({
            "check": "General Network Check",
            "status": "WARNING",
            "evidence": (
                "Run appropriate show commands and "
                "verify the network configuration."
            )
        })

    return results


# ============================================================
# TEST PROGRAM
# ============================================================

if __name__ == "__main__":

    checker = NetworkRuleChecker()

    results = checker.run_all_checks()

    print("=" * 60)
    print("NetSage AI - Deterministic Rule Checker")
    print("=" * 60)

    for result in results:

        print()
        print("Check   :", result["check"])
        print("Status  :", result["status"])
        print("Evidence:", result["evidence"])

    print()
    print("=" * 60)

    failed = sum(
        1
        for result in results
        if result["status"] == "FAIL"
    )

    passed = len(results) - failed

    print("Total checks :", len(results))
    print("Passed       :", passed)
    print("Failed       :", failed)

    print("=" * 60)