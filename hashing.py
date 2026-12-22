import hashlib
import os


def calculate_hash(filename):
    sha256 = hashlib.sha256()

    with open(filename, "rb") as file:
        while True:
            data = file.read(4096)

            if not data:
                break

            sha256.update(data)

    return sha256.hexdigest()


def save_hash(filename):
    file_hash = calculate_hash(filename)

    hash_file = filename + ".sha256"

    with open(hash_file, "w") as file:
        file.write(file_hash)

    print("Original hash saved successfully!")
    print("SHA-256:", file_hash)


def verify_integrity(filename):
    hash_file = filename + ".sha256"

    if not os.path.exists(hash_file):
        print("Original hash not found!")
        return

    with open(hash_file, "r") as file:
        original_hash = file.read().strip()

    current_hash = calculate_hash(filename)

    if current_hash == original_hash:
        print("File integrity verified! No changes detected.")
    else:
        print("WARNING! File has been modified!")