import time

def slow_print(text, delay=0.02):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print()

def ip_log_game():
    slow_print("\n[ NETWORK LOG RECOVERY MODULE LOADED ]", 0.03)
    time.sleep(0.3)

    slow_print("\nRecovered Partial Logs:", 0.03)
    time.sleep(0.3)

    logs = [
        "192.168.1.10  -> PLC1     AUTH OK",
        "192.168.1.11  -> HMI2     AUTH OK",
        "172.16.0.55   -> SCADA    SESSION CLOSED",
        "10.45.33.8    -> PLC1     AUTH FAIL",
        "192.168.1.12  -> HMI3     AUTH OK",
        "203.55.81.21  -> SCADA    MULTIPLE FAILURES" ,
        "10.0.0.5      -> HMI1     AUTH OK",
        "192.168.1.14  -> PLC2     AUTH OK",
    ]

    for line in logs:
        slow_print("  " + line, 0.01)
        time.sleep(0.05)

    slow_print("""
INSTRUCTIONS:
• One IP shows repeated system access failures.
• Identify the intruder’s IP address.
""", 0.02)

    correct_ip = "203.55.81.21"

    while True:
        ans = input("\nEnter suspicious IP: ").strip()
        if ans == correct_ip:
            slow_print("\n[✓] Intruder identified.", 0.03)
            slow_print("Key in: flag{intruder_ip_identified}\n", 0.03)
            break
        else:
            slow_print("[X] Incorrect. Log correlation mismatch.\n", 0.02)

if __name__ == "__main__":
    ip_log_game() 
