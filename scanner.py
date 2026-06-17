import socket
import threading
from datetime import datetime

target = input("Enter target IP or hostname: ")
print(f"\nScanning target: {target}")
print(f"Started at: {datetime.now()}")
print("-" * 50)

open_ports = []
lock = threading.Lock()

def scan_port(port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        result = sock.connect_ex((target, port))
        if result == 0:
            with lock:
                open_ports.append(port)
                print(f"[OPEN] Port {port}")
        sock.close()
    except:
        pass

threads = []
for port in range(1, 1025):
    t = threading.Thread(target=scan_port, args=(port,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print("-" * 50)
print(f"Scan complete. {len(open_ports)} open ports found.")