import os
from cryptography.fernet import Fernet
from key_manager import load_key


def encrypt_file(filename):
    key = load_key()
    fernet = Fernet(key)

    with open(filename, "rb") as file:
        original_data = file.read()

    encrypted_data = fernet.encrypt(original_data)

    output_file = os.path.join(
        "encrypted_files",
        os.path.basename(filename) + ".encrypted"
    )

    with open(output_file, "wb") as file:
        file.write(encrypted_data)

    print("File encrypted successfully!")
    print("Encrypted file:", output_file)


def decrypt_file(filename):
    key = load_key()
    fernet = Fernet(key)

    with open(filename, "rb") as file:
        encrypted_data = file.read()

    decrypted_data = fernet.decrypt(encrypted_data)

    output_name = os.path.basename(filename).replace(
        ".encrypted", "_decrypted"
    )

    output_file = os.path.join("decrypted_files", output_name)

    with open(output_file, "wb") as file:
        file.write(decrypted_data)

    print("File decrypted successfully!")
    print("Decrypted file:", output_file)