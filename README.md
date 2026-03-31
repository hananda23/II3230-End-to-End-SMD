# 🔐 End-to-End Secure Message Delivery

## 📌 Deskripsi

Proyek ini merupakan implementasi sederhana dari skenario pengiriman pesan aman secara end-to-end antara dua entitas, yaitu Alice (pengirim) dan Bob (penerima).

Sistem ini menggabungkan beberapa teknik kriptografi untuk menjamin:

* Kerahasiaan data (confidentiality)
* Integritas data (integrity)
* Keaslian pengirim (authenticity)

---

## ⚙️ Teknologi yang Digunakan

* Python 3
* Library cryptography
* Socket Programming (TCP)

---

## 🔐 Algoritma yang Digunakan

* AES (Advanced Encryption Standard) → enkripsi pesan
* RSA (Rivest-Shamir-Adleman) → enkripsi kunci simetris
* SHA-256 → hashing untuk integritas data
* RSA Digital Signature → autentikasi pengirim

---

## 🧩 Struktur Project

```
project/
│
├── keys/
│   ├── alice_private.pem
│   ├── alice_public.pem
│   ├── bob_private.pem
│   └── bob_public.pem
│
├── alice.py
├── bob.py
├── generate_keys.py
└── README.md
```

---

## 🔄 Alur Sistem

1. Alice membuat plaintext
2. Alice menghasilkan symmetric key (AES)
3. Alice mengenkripsi plaintext menjadi ciphertext
4. Alice mengenkripsi symmetric key dengan public key Bob (RSA)
5. Alice membuat hash menggunakan SHA-256
6. Alice membuat digital signature menggunakan private key Alice
7. Alice mengirim payload ke Bob melalui socket
8. Bob menerima payload
9. Bob mendekripsi symmetric key menggunakan private key Bob
10. Bob mendekripsi ciphertext
11. Bob memverifikasi hash
12. Bob memverifikasi digital signature

---

## 📦 Format Payload

Data yang dikirim dari Alice ke Bob dalam format JSON:

{
"ciphertext": "...",
"encrypted_key": "...",
"iv": "...",
"hash": "...",
"signature": "..."
}

---

## 🚀 Cara Menjalankan

1. Buka Terminal

2. Install dependency
   pip install cryptography

3. Generate key
   python generate_keys.py

4. Jalankan Bob (server)
   python bob.py

5. Buka Terminal lain

6. Jalankan Alice (client)
   python alice.py

---

## 🖥️ Output Contoh

Bob is listening...
Decrypted message: Password bank ku 123456
Hash valid: True
Signature valid: True

---

## ⚠️ Catatan

* Folder keys/ tidak di-commit ke repository karena berisi private key
---

## 👥 Penulis

* Ananda Farhan Raihandra - 18222084
