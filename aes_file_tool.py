from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
import os

def generate_key():
    return get_random_bytes(32)  # 256-bit key

def encrypt_file(input_file, output_file, key):
    with open(input_file, 'rb') as f:
        data = f.read()

    cipher = AES.new(key, AES.MODE_GCM)
    ciphertext, tag = cipher.encrypt_and_digest(data)

    with open(output_file, 'wb') as f:
        f.write(cipher.nonce)      # 16 bytes
        f.write(tag)               # 16 bytes
        f.write(ciphertext)

    print("File encrypted successfully.")

def decrypt_file(input_file, output_file, key):
    with open(input_file, 'rb') as f:
        nonce = f.read(16)
        tag = f.read(16)
        ciphertext = f.read()

    try:
        cipher = AES.new(key, AES.MODE_GCM, nonce=nonce)
        data = cipher.decrypt_and_verify(ciphertext, tag)

        with open(output_file, 'wb') as f:
            f.write(data)

        print("File decrypted successfully.")

    except ValueError:
        print("Decryption failed! Incorrect key or corrupted file.")

def main():
    key = generate_key()
    print("Generated Key (SAVE THIS):", key.hex())

    while True:
        print("\n1. Encrypt File")
        print("2. Decrypt File")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == '1':
            encrypt_file("original.txt", "encrypted_file.enc", key)

        elif choice == '2':
            decrypt_file("encrypted_file.enc", "decrypted_file.txt", key)

        elif choice == '3':
            break

        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()
