import hashlib
import os

def calculate_hash(filename):
    sha256 = hashlib.sha256()

    with open(filename, "rb") as file:
        for data in iter(lambda: file.read(4096), b""):
            sha256.update(data)

    return sha256.hexdigest()


filename = "sample.txt"
hash_file = "file_hash.txt"

if not os.path.exists(filename):
    print("File not found!")

else:
    current_hash = calculate_hash(filename)

    if not os.path.exists(hash_file):
        with open(hash_file, "w") as file:
            file.write(current_hash)

        print("Baseline hash created successfully!")

    else:
        with open(hash_file, "r") as file:
            original_hash = file.read().strip()

        if current_hash == original_hash:
            print("File is SAFE. No changes detected.")

        else:
            print("WARNING! File has been MODIFIED!")
            print("Original hash preserved.")
