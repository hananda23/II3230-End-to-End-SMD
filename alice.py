import socket
import json
import base64
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
import os

# Load keys
with open("keys/bob_public.pem", "rb") as f:
    bob_public = serialization.load_pem_public_key(f.read())

with open("keys/alice_private.pem", "rb") as f:
    alice_private = serialization.load_pem_private_key(f.read(), password=None)

# Plaintext
plaintext = b"Password Bank ku adalah 123456"

# AES Key
aes_key = os.urandom(32)
iv = os.urandom(16)

# Encrypt plaintext
cipher = Cipher(algorithms.AES(aes_key), modes.CFB(iv))
encryptor = cipher.encryptor()
ciphertext = encryptor.update(plaintext)

# Encrypt AES key (RSA)
encrypted_key = bob_public.encrypt(
    aes_key,
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)

# Hash plaintext
digest = hashes.Hash(hashes.SHA256())
digest.update(plaintext)
hash_value = digest.finalize()

# Digital Signature - RSA Signature
signature = alice_private.sign(
    hash_value,
    padding.PSS(
        mgf=padding.MGF1(hashes.SHA256()),
        salt_length=padding.PSS.MAX_LENGTH
    ),
    hashes.SHA256()
)

# Payload
payload = {
    "ciphertext": base64.b64encode(ciphertext).decode(),
    "encrypted_key": base64.b64encode(encrypted_key).decode(),
    "iv": base64.b64encode(iv).decode(),
    "hash": base64.b64encode(hash_value).decode(),
    "signature": base64.b64encode(signature).decode()
}

print("\n===== ALICE SIDE =====")

print("\nPlaintext:")
print(plaintext.decode())

print("\nSymmetric Key (AES) [partial]:")
print(aes_key.hex()[:20] + "...")  # disamarkan

print("\nInitialization Vector (IV):")
print(base64.b64encode(iv).decode())

print("\nCiphertext:")
print(base64.b64encode(ciphertext).decode())

print("\nEncrypted Symmetric Key:")
print(base64.b64encode(encrypted_key).decode())

print("\nHash (SHA-256):")
print(base64.b64encode(hash_value).decode())

print("\nDigital Signature:")
print(base64.b64encode(signature).decode())

print("\n========================\n")

# Send to Bob
HOST = "127.0.0.1"
PORT = 5000

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))
client.send(json.dumps(payload).encode())
client.close()

print("Data sent from Alice!")