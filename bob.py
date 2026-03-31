import socket
import json
import base64
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

# Load keys
with open("keys/bob_private.pem", "rb") as f:
    bob_private = serialization.load_pem_private_key(f.read(), password=None)

with open("keys/alice_public.pem", "rb") as f:
    alice_public = serialization.load_pem_public_key(f.read())

# Server
HOST = "127.0.0.1"
PORT = 5000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(1)

print("Bob is listening...")
conn, addr = server.accept()

data = conn.recv(4096)
payload = json.loads(data.decode())

# Decode
ciphertext = base64.b64decode(payload["ciphertext"])
encrypted_key = base64.b64decode(payload["encrypted_key"])
iv = base64.b64decode(payload["iv"])
received_hash = base64.b64decode(payload["hash"])
signature = base64.b64decode(payload["signature"])

# Decrypt AES key
aes_key = bob_private.decrypt(
    encrypted_key,
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)

# Decrypt message
cipher = Cipher(algorithms.AES(aes_key), modes.CFB(iv))
decryptor = cipher.decryptor()
plaintext = decryptor.update(ciphertext)

# Hash check
digest = hashes.Hash(hashes.SHA256())
digest.update(plaintext)
new_hash = digest.finalize()

# Verify signature
try:
    alice_public.verify(
        signature,
        new_hash,
        padding.PSS(
            mgf=padding.MGF1(hashes.SHA256()),
            salt_length=padding.PSS.MAX_LENGTH
        ),
        hashes.SHA256()
    )
    signature_valid = True
except:
    signature_valid = False

print("Decrypted message:", plaintext.decode())
print("Hash valid:", received_hash == new_hash)
print("Signature valid:", signature_valid)