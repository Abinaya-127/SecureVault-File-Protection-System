from cryptography.fernet import Fernet
import os


KEY_FILE = "secret.key"


def generate_key():
    if not os.path.exists(KEY_FILE):
        key = Fernet.generate_key()

        with open(KEY_FILE, "wb") as file:
            file.write(key)

        print("Encryption key generated successfully!")

    else:
        print("Encryption key already exists!")


def load_key():
    if not os.path.exists(KEY_FILE):
        raise FileNotFoundError("Encryption key not found!")

    with open(KEY_FILE, "rb") as file:
        return file.read()