from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
import base64

KEY = b'ThisIsASecretKey'  # 16 bytes key for AES

def encrypt_message(message):
    cipher = AES.new(KEY, AES.MODE_CFB)
    iv = cipher.iv
    ciphertext = cipher.encrypt(message.encode())
    return base64.b64encode(iv + ciphertext).decode()

def decrypt_message(ciphertext):
    data = base64.b64decode(ciphertext)
    iv = data[:16]
    encrypted_msg = data[16:]
    cipher = AES.new(KEY, AES.MODE_CFB, iv=iv)
    return cipher.decrypt(encrypted_msg).decode()