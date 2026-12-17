from pathlib import Path

from integrity import create_baseline, check_integrity


PROJECT_DIR = Path(__file__).resolve().parent
FILE_NAME = "test_files/system_config.txt"
BASELINE_NAME = "baseline.json"


def main():
    file_path = PROJECT_DIR / FILE_NAME
    baseline_path = PROJECT_DIR / BASELINE_NAME

    print("SECURITY INTEGRITY MONITOR")
    print("1. Create baseline")
    print("2. Check integrity")

    choice = input("Choose 1 or 2: ").strip()

    if choice == "1":
        print("Only create a baseline from known, correct file content.")
        print("This will replace any existing baseline.")

        confirmation = input("Type CREATE to continue: ").strip()

        if confirmation != "CREATE":
            print("Baseline was not changed.")
            return

        result = create_baseline(FILE_NAME, BASELINE_NAME)
        print(f"Result: {result}")

    elif choice == "2":
        result = check_integrity(FILE_NAME, BASELINE_NAME)

        print(f"File: {FILE_NAME}")
        print("Algorithm: SHA-256")
        print(
            "Baseline available: "
            + ("YES" if baseline_path.is_file() else "NO")
        )
        print(
            "Current file available: "
            + ("YES" if file_path.is_file() else "NO")
        )
        print(f"Integrity status: {result}")

    else:
        print("Invalid choice.")


if __name__ == "__main__":
    import os

    os.chdir(PROJECT_DIR)
    main()
