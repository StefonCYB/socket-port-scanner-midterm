import socket
import time
from datetime import datetime

# Simple TCP port scanner for localhost and scanme.nmap.org.
# Scans a range of ports and shows which ones are open.

print(f"[{datetime.now()}] Port scanner started.")

# Ask the user for a host to scan
host = input("Enter host to scan (127.0.0.1, localhost, or scanme.nmap.org): ").strip()

# Only allow safe, authorized hosts
allowed_hosts = ["127.0.0.1", "localhost", "scanme.nmap.org"]

if host not in allowed_hosts:
    print(f"[{datetime.now()}] This host is not authorized for scanning.")
    print("Allowed hosts: 127.0.0.1, localhost, scanme.nmap.org")
    exit()

# Ask the user for a port range
try:
    start_port = int(input("Start port (1-65535): "))
    end_port = int(input("End port (1-65535): "))
except ValueError:
    print(f"[{datetime.now()}] Ports must be numbers.")
    exit()

# Validate the port range
if start_port < 1 or end_port > 65535 or start_port > end_port:
    print(f"[{datetime.now()}] Invalid port range. Make sure 1 <= start <= end <= 65535.")
    exit()

# Try to resolve the host name (helps catch some errors early)
try:
    socket.gethostbyname(host)
except socket.gaierror:
    print(f"[{datetime.now()}] Host could not be resolved. Check the name/IP.")
    exit()

print(f"\n[{datetime.now()}] Scanning {host} from port {start_port} to {end_port}...\n")

open_ports = []

try:
    for port in range(start_port, end_port + 1):
        # Create a new TCP socket for each port
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1)  # 1 second timeout for each port

        # connect_ex() returns 0 if the port is open
        result = s.connect_ex((host, port))

        if result == 0:
            print(f"[{datetime.now()}] Port {port} OPEN")
            open_ports.append(port)
        else:
            print(f"[{datetime.now()}] Port {port} closed")

        s.close()

        # Small delay to avoid aggressive scanning (ethical guideline)
        time.sleep(0.05)

except KeyboardInterrupt:
    print(f"\n[{datetime.now()}] Scan interrupted by user (Ctrl+C).")

# Print a summary at the end
print(f"\n[{datetime.now()}] Scan finished.")

if open_ports:
    print("Open ports:", open_ports)
else:
    print("No open ports found.")
