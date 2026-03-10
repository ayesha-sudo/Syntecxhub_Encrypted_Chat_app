import socket
import threading
from encryption import encrypt_message, decrypt_message

HOST = '127.0.0.1'
PORT = 5000

username = input("Enter your username: ")

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

client.send(username.encode())

def receive_messages():
    while True:
        try:
            encrypted_message = client.recv(1024).decode()
            message = decrypt_message(encrypted_message)
            print("\nFriend:", message)
        except:
            break

def send_messages():
    while True:
        message = input()
        encrypted = encrypt_message(message)
        client.send(encrypted.encode())

threading.Thread(target=receive_messages).start()
threading.Thread(target=send_messages).start()