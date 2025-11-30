# config.py

# Konfigurasi koneksi MySQL
DB_CONFIG = {
    "host": "localhost",
    "user": "root",          # ganti sesuai user MySQL kamu
    "password": "",          # ganti sesuai password MySQL kamu
    "database": "crud_xor_demo",
}

# Kunci untuk XOR Stream Cipher
# Di dunia nyata, kunci HARUS disimpan aman (misalnya environment variable)
SECRET_KEY = "kunci_rahasia_sangat_aman"