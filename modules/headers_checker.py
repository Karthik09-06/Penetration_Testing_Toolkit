# modules/headers_checker.py
import requests

def run():
    try:
        url = input("Enter target URL: ")
        response = requests.get(url)
        print("\n--- HTTP Headers ---")
        for header, value in response.headers.items():
            print(f"{header}: {value}")
    except requests.RequestException as e:
        print(f"Request failed: {e}")
