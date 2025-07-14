# modules/ip_locator.py
import requests
import re

def is_private_ip(ip):
    private_ranges = [
        r"^10\.",                     # 10.0.0.0 – 10.255.255.255
        r"^172\.(1[6-9]|2[0-9]|3[0-1])\.",  # 172.16.0.0 – 172.31.255.255
        r"^192\.168\.",              # 192.168.0.0 – 192.168.255.255
        r"^127\.",                   # Loopback
        r"^169\.254\.",              # Link-local
        r"^192\.0\.0\.",             # Reserved (IETF)
        r"^0\."                      # "This host on this network"
    ]
    return any(re.match(pattern, ip) for pattern in private_ranges)

def run():
    ip = input("Enter IP address (leave blank to detect your IP): ").strip()

    # Auto-detect user's IP if blank
    if ip == "":
        try:
            print("[*] Detecting your public IP...")
            ip = requests.get("https://api.ipify.org").text
            print(f"[+] Your IP: {ip}")
        except:
            print("[!] Failed to detect your IP.")
            return

    # Warn if private/reserved
    if is_private_ip(ip):
        print("[!] This IP appears to be private or reserved. Geolocation may not work.")
    
    try:
        print(f"[*] Getting geolocation info for {ip}...")
        r = requests.get(f"http://ip-api.com/json/{ip}").json()

        if r['status'] == 'fail':
            print(f"[!] Error: {r['message']}")
            return

        if not r['country'] or r['lat'] == 0:
            print("[!] IP is reserved, private, or unassigned. No geolocation available.")
            return

        print(f"\n--- IP Geolocation Info ---")
        print(f"IP: {ip}")
        print(f"Country: {r['country']}")
        print(f"Region: {r['regionName']}")
        print(f"City: {r['city']}")
        print(f"ZIP: {r['zip']}")
        print(f"Timezone: {r['timezone']}")
        print(f"Latitude: {r['lat']}")
        print(f"Longitude: {r['lon']}")
        print(f"ISP: {r['isp']}")
        print(f"Organization: {r['org']}")

    except Exception as e:
        print(f"[!] Failed to get geolocation info: {e}")
