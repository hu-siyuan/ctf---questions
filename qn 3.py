import time
import random

def slow_print(text, delay=0.02):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print()

def glitch_line():
    chars = "ABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890!@#$%^&*()"
    line = "".join(random.choice(chars) for _ in range(random.randint(10, 25)))
    return line

def glitch_effect():
    slow_print("\n[ACCESSING SYSTEM DECODE MODULE...]", 0.05)
    time.sleep(0.5)

    slow_print("[INFO] Loading network recovery routines...]", 0.03)
    time.sleep(0.3)

    for _ in range(3):
        slow_print("[GLITCH] " + glitch_line(), 0.001)

def play_password_game():
    
    d = "A4F0"
    slow_print("\n[ SYSTEM PASSWORD CHECKPOINT ]", 0.03)

    slow_print("""
INSTRUCTIONS:
• The password is 4 characters.
• * = correct character in wrong position
  ✓ = correct character in the correct position
• Deduce the correct password from the attempts above.
""", 0.01)

    # Attempts shown to the player (correct password removed)
    attempts = {
        "A9F2": "2 ✓",
        "4AF0": "2 ✓ 2*",
        "A427":"2 ✓",
    }

    slow_print("Password Attempts Log:\n", 0.02)

    for guess, clue in attempts.items():
        slow_print(f" > {guess}  -->  {clue}", 0.01)

    # Player guessing loop
    while True:
        entry = input("\nEnter password guess: ").strip().upper()

        if entry == d:
            slow_print("\n[✓] Password verified.", 0.03)
            slow_print("Key in: flag{system_restored}\n", 0.03)
            break
        else:
            slow_print("[X] Incorrect. System integrity check failed.", 0.02)


def main():
    slow_print("Secure Terminal Booting...", 0.03)
    start = input("Enter start password to continue: ").strip()

    if start != "harrisonlikeslollipop":
        slow_print("Incorrect start key. Access denied.", 0.03)
        return

    slow_print("Access Granted.\n", 0.03)
    glitch_effect()
    play_password_game()

if __name__ == "__main__":
    main()
