import socket

def scan_ports(target, start=1, end=200):
    print(f"Scanning {target} from port {start} to {end}...")
    open_ports = []
    for port in range(start, end + 1):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.3)
        result = s.connect_ex((target, port))
        if result == 0:
            open_ports.append(port)
        s.close()
    return open_ports

if __name__ == "__main__":
    target = input("Enter target IP (ex: 127.0.0.1): ")
    ports = scan_ports(target)
    if ports:
        print("Open ports:", ports)
    else:
        print("No open ports found.")