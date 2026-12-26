# TCP socket server: sends the contents of mytext.txt to each client.
import socket
from pathlib import Path

HOST = "127.0.0.1"
PORT = 60000
FILE_NAME = Path(__file__).with_name("mytext.txt")

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen(5)
    print(f"Server listening on {HOST}:{PORT}")

    while True:
        connection, address = server.accept()
        with connection:
            print("Got connection from", address)
            request = connection.recv(1024)
            print("Server received:", request.decode(errors="replace"))

            if FILE_NAME.exists():
                content = FILE_NAME.read_bytes()
            else:
                content = b"mytext.txt was not found. Create this file beside client.py.\n"

            connection.sendall(content)
            connection.sendall(b"\n-> Thank you for connecting")
            print("Done sending")
