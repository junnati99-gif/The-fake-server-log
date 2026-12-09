
from collections import defaultdict
import ipaddress

# Configuration
FAILED_THRESHOLD = 3
LOG_FILE = "server_access.log"


def analyze_logs():

    failed_attempts = defaultdict(int)

    total_entries = 0
    successful_entries = 0
    failed_entries = 0
    invalid_entries = 0

    print("[*] Starting Server Log Analysis...\n")

    try:
        with open(LOG_FILE, "r") as file:

            for line in file:

                line = line.strip()

                if not line:
                    continue

                total_entries += 1

                # Extract login status
                status_part = line.partition("Status: ")[2]
                status = status_part.split()[0] if status_part else ""

                if status == "SUCCESS":
                    successful_entries += 1
                    continue

                if status != "FAILED":
                    continue

                failed_entries += 1

                # Extract IP address
                ip_part = line.partition("IP: ")[2]
                ip = ip_part.split()[0] if ip_part else ""

                try:
                    ipaddress.ip_address(ip)
                except ValueError:
                    invalid_entries += 1
                    continue

                failed_attempts[ip] += 1

        print("[*] Analysis Summary")
        print("-------------------------")
        print(f"Total log entries: {total_entries}")
        print(f"Successful logins: {successful_entries}")
        print(f"Failed login entries: {failed_entries}")
        print(f"Invalid IP entries: {invalid_entries}")

        alerts_triggered = False

        print("\n[*] Security Alerts")
        print("-------------------------")

        for ip, count in failed_attempts.items():

            if count >= FAILED_THRESHOLD:

                print("\n[!] SUSPICIOUS ACTIVITY DETECTED")
                print(f"Flagged IP: {ip}")
                print(f"Failed attempts: {count}")
                print("Recommendation: Review logs and investigate activity.")

                alerts_triggered = True

        if not alerts_triggered:
            print("No IP addresses reached the configured threshold.")

        print("\n[*] Analysis Complete.")

    except FileNotFoundError:
        print(f"[ERROR] Log file '{LOG_FILE}' was not found.")


if __name__ == "__main__":
    analyze_logs()
