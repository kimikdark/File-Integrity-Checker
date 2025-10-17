import hashlib
import os
import sys


def calculate_hash(file_path): #Calculate SHA-256 hash of a file.

    with open(file_path, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def create_baseline(directory): #Create a baseline of file checksums in the specified directory.

    baseline = {}
    for file_name in os.listdir(directory):
        full_path = os.path.join(directory, file_name)
        if os.path.isfile(full_path) and not file_name.endswith('.baseline'):
            baseline[file_name] = calculate_hash(full_path)

    # Save baseline to a file
    baseline_file = os.path.join(directory, 'checksums.baseline')
    with open(baseline_file, 'w') as f:
        for file_name, hash_val in baseline.items():
            f.write(f"{hash_val} {file_name}\n")
    print(f"Baseline created with {len(baseline)} files")
    return baseline


def verify_integrity(directory): #Verify the integrity of files against the baseline.

    baseline_file = os.path.join(directory, 'checksums.baseline')
    if not os.path.exists(baseline_file):
        print("ERROR: Baseline file not found")
        return

    # Load baseline
    baseline = {}
    with open(baseline_file, 'r') as f:
        for line in f:
            parts = line.strip().split(' ', 1)
            if len(parts) == 2:
                hash_val, file_name = parts
                baseline[file_name] = hash_val

    # Verify files
    altered = 0
    for file_name, expected_hash in baseline.items():
        file_path = os.path.join(directory, file_name)
        if os.path.exists(file_path):
            current_hash = calculate_hash(file_path)
            if current_hash == expected_hash:
                print(f"OK: {file_name}")
            else:
                print(f"ALTERED: {file_name}")
                altered += 1
        else:
            print(f"REMOVED: {file_name}")
            altered += 1

    print(f"\nSummary: {altered} files altered")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python3 hash_checker.py [create|verify] <directory>")
        sys.exit(1)

    command = sys.argv[1]
    directory = sys.argv[2]

    if command == "create":
        create_baseline(directory)
    elif command == "verify":
        verify_integrity(directory)
    else:
        print("Invalid command. Use 'create' or 'verify'.")