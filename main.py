from encryption import encrypt_file, decrypt_file
from key_manager import generate_key
from hashing import save_hash, verify_integrity
import os


def main():

    generate_key()

    while True:

        print("\n====================================")
        print("     SECURE FILE PROTECTION SYSTEM")
        print("====================================")

        print("1. Encrypt File")
        print("2. Decrypt File")
        print("3. Save File Hash")
        print("4. Verify File Integrity")
        print("5. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":

            name = input("Enter file name (example: sample.txt): ")
            filename = os.path.join("input_files", name)

            if os.path.exists(filename):
                encrypt_file(filename)
            else:
                print("File not found in input_files folder!")

        elif choice == "2":

            name = input("Enter encrypted file name: ")
            filename = os.path.join("encrypted_files", name)

            if os.path.exists(filename):
                decrypt_file(filename)
            else:
                print("Encrypted file not found!")

        elif choice == "3":

            name = input("Enter file name (example: sample.txt): ")
            filename = os.path.join("input_files", name)

            if os.path.exists(filename):
                save_hash(filename)
            else:
                print("File not found!")

        elif choice == "4":

            name = input("Enter file name (example: sample.txt): ")
            filename = os.path.join("input_files", name)

            if os.path.exists(filename):
                verify_integrity(filename)
            else:
                print("File not found!")

        elif choice == "5":

            print("Exiting Secure File Protection System.")
            break

        else:

            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()