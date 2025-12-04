import socket
from datetime import datetime

# Simple TCP server that listens for one client and echoes messages.

HOST = "127.0.0.1"
PORT = 5050

# Create the TCP socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# FIX: Allow the port to be reused right away if it was recently in use
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

try:
    print(f"[{datetime.now()}] Starting server...")

    # Bind and listen
    server_socket.bind((HOST, PORT))
    server_socket.listen(1)
    print(f"[{datetime.now()}] Server listening on {HOST}:{PORT}")

    # Accept a client
    client_socket, client_addr = server_socket.accept()
    print(f"[{datetime.now()}] Client connected from {client_addr}")

    while True:
        # Receive up to 1024 bytes
        data = client_socket.recv(1024).decode()

        if not data:
            print(f"[{datetime.now()}] Client disconnected.")
            break

        message = data.strip()
        print(f"[{datetime.now()}] Client said: {message}")

        # Client sends quit or exit → close connection
        if message.lower() in ("quit", "exit"):
            client_socket.sendall("Server: Goodbye! Closing connection.\n".encode())
            print(f"[{datetime.now()}] Sent goodbye message.")
            break

        # Echo the message back to the client
        response = f"Server received: {message}\n"
        client_socket.sendall(response.encode())

except KeyboardInterrupt:
    print(f"\n[{datetime.now()}] Server interrupted by user (Ctrl+C).")

except socket.error as e:
    print(f"[{datetime.now()}] Socket error: {e}")

finally:
    server_socket.close()
    print(f"[{datetime.now()}] Server shut down.")
