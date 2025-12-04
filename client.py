import socket
from datetime import datetime

# Simple TCP client that connects to the server and exchanges messages.

HOST = "127.0.0.1"  # Server IP address
PORT = 5050        # Server port number

# Create the TCP socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

print(f"[{datetime.now()}] Starting client...")

try:
    # Try to connect to the server
    client_socket.connect((HOST, PORT))
    print(f"[{datetime.now()}] Connected to server at {HOST}:{PORT}")

except ConnectionRefusedError:
    # This happens if the server is not running
    print(f"[{datetime.now()}] Connection refused. The server may not be running.")
    exit()

except socket.gaierror:
    # This happens if the host name/IP is invalid
    print(f"[{datetime.now()}] Invalid server address. Check the IP/hostname.")
    exit()

try:
    while True:
        # Ask the user for a message to send
        msg = input("You> ").strip()

        # Ignore empty input
        if not msg:
            continue

        # Send the message to the server
        client_socket.sendall((msg + "\n").encode())
        print(f"[{datetime.now()}] Sent: {msg}")

        # If the user wants to quit, expect a final message then exit
        if msg.lower() in ("quit", "exit"):
            data = client_socket.recv(1024).decode()
            print("Server:", data.strip())
            print(f"[{datetime.now()}] Closing client connection.")
            break

        # Wait for a response from the server
        data = client_socket.recv(1024).decode()

        # If no data, the server closed the connection
        if not data:
            print(f"[{datetime.now()}] Server closed the connection.")
            break

        print("Server:", data.strip())

except KeyboardInterrupt:
    # Handle Ctrl+C on the client side
    print(f"\n[{datetime.now()}] Client interrupted by user (Ctrl+C).")

finally:
    # Always close the socket when finished
    client_socket.close()
    print(f"[{datetime.now()}] Client socket closed.")
