import socket
import threading
from encryption import decrypt_message

HOST = '127.0.0.1'
PORT = 5000

clients = []
usernames = {}

def broadcast(message, client_socket):
    for client in clients:
        if client != client_socket:
            client.send(message)

def handle_client(client_socket, addr):
    username = client_socket.recv(1024).decode()
    usernames[client_socket] = username
    print(f"{username} connected from {addr}")

    while True:
        try:
            encrypted_message = client_socket.recv(1024).decode()
            if not encrypted_message:
                break

            message = decrypt_message(encrypted_message)
            full_message = f"{username}: {message}"

            print(full_message)

            with open("chat_log.txt","a") as log:
                log.write(full_message + "\n")

            broadcast(encrypted_message.encode(), client_socket)

        except:
            break

    clients.remove(client_socket)
    print(username, "disconnected")
    client_socket.close()

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

print("Server started...")

while True:
    client_socket, addr = server.accept()
    clients.append(client_socket)

    thread = threading.Thread(target=handle_client, args=(client_socket, addr))
    thread.start()