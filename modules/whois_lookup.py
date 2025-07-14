# modules/whois_lookup.py
import whois

def run():
    try:
        domain = input("Enter domain for WHOIS lookup: ")
        info = whois.whois(domain)
        print(info)
    except Exception as e:
        print(f"Error fetching WHOIS data: {e}")
