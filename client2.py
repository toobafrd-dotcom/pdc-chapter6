# TCP socket client: requests a file from client.py (the server).
import socket

HOST = "127.0.0.1"
PORT = 60000

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
    client.connect((HOST, PORT))
    client.sendall(b"Please send the file.")
    chunks = []

    while True:
        data = client.recv(1024)
        if not data:
            break
        chunks.append(data)

print(b"".join(chunks).decode(errors="replace"))
