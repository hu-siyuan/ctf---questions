import time
import webbrowser

def slow_print(text, delay=0.02):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print()

def open_doc(name, url):
    slow_print(f"\nOpening {name} in your web browser...\n")
    webbrowser.open(url)

def main_menu():
    slow_print("==== SCADA SYSTEM ACCESS TERMINAL ====", 0.01)
    slow_print("The system is locked due to a sudden power failure.\n", 0.01)
    
    while True:
        slow_print("""
Select a file to open:

1. Maintenance Log Archive
2. Shift Supervisor Notes
3. System Decode File

Enter your choice (1-3):
        """, 0.01)

        choice = input("> ").strip()

        if choice == "1":
            open_doc(
                "Maintenance Log Archive",
                "https://docs.google.com/document/d/1u8jXwqW1NIBuneX30huNXkyx2j4aSlgNB8mXbT4Om-E/edit?usp=sharing"
            )

        elif choice == "2":
            open_doc(
                "Shift Supervisor Notes",
                "https://docs.google.com/document/d/1g0EvDanUfhHwRDclbCQ58hHZLvvpbigTLYsDx1IRbH0/edit?usp=sharing"
            )

        elif choice == "3":
            open_doc(
                "System Decode File",
                "https://docs.google.com/spreadsheets/d/1Z55MOsjsBzU4_VlhsFxVMGND0PV8M-YxXTx6OIE2c4w/edit?usp=sharing"
            )
            break

        else:
            slow_print("Invalid selection. Please enter 1, 2, or 3.\n")

if __name__ == "__main__":
    main_menu()
