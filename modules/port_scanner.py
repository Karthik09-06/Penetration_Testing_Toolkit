# modules/port_scanner.py
import socket

def run():
    try:
        target = input("Enter IP or domain to scan: ")
        ports = [21, 22, 23, 80, 443, 3306]

        print(f"\nScanning {target}...")
        for port in ports:
            sock = socket.socket()
            sock.settimeout(1)
            try:
                sock.connect((target, port))
                print(f"[+] Port {port} is OPEN")
            except:
                pass
            finally:
                sock.close()
    except Exception as e:
        print(f"Error: {e}")
