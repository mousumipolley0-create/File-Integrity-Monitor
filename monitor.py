import hashlib
import os
import json
import time

# Function to calculate file hash
def calculate_hash(filepath):
    """Calculates the SHA-256 hash of a file."""
    sha256_hash = hashlib.sha256()
    with open(filepath, "rb") as f:
        # Read file in 4KB chunks
        for byte_block in iter(lambda: f.read(4096), b""):
            sha256_hash.update(byte_block)
    return sha256_hash.hexdigest()

def main():
    # Folder to monitor
    folder_path = "."
    baseline_file = "baseline.json"
    
    # 1. Create or load baseline
    if not os.path.exists(baseline_file):
        print("Creating initial baseline...")
        baseline = {}
        for filename in os.listdir(folder_path):
            if filename.endswith(".txt"): # Only monitor text files
                baseline[filename] = calculate_hash(filename)
        with open(baseline_file, "w") as f:
            json.dump(baseline, f, indent=4)
        print("Baseline created.")
    else:
        # 2. Monitoring loop
        print("Monitoring... (Press Ctrl+C to stop)")
        with open(baseline_file, "r") as f:
            baseline = json.load(f)
            
        while True:
            for filename in baseline:
                if os.path.exists(filename):
                    current_hash = calculate_hash(filename)
                    if current_hash != baseline[filename]:
                        print(f"[ALERT] {filename} has been modified!")
            time.sleep(5)

if __name__ == "__main__":
    main()
