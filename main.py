from integrity import create_baseline, check_integrity


file_path = "test_files/system_config.txt"
baseline_path = "baseline.json"

print("SECURITY INTEGRITY MONITOR")
print("1. Create baseline")
print("2. Check integrity")

choice = input("Choose 1 or 2: ")

if choice == "1":
    confirmation = input("Type CREATE to save or replace the baseline: ")

    if confirmation == "CREATE":
        result = create_baseline(file_path, baseline_path)
        print(result)
    else:
        print("Baseline was not changed.")

elif choice == "2":
    result = check_integrity(file_path, baseline_path)

    print(f"File: {file_path}")
    print("Algorithm: SHA-256")
    print(f"Integrity status: {result}")

else:
    print("Invalid choice.")
