# main.py
import modules.port_scanner as ps
import modules.brute_forcer as bf
import modules.whois_lookup as wl
import modules.headers_checker as hc
import modules.ip_locator as ip


def main():
    print("\n--- Penetration Testing Toolkit ---")
    print("1. Port Scanner")
    print("2. Brute Forcer")
    print("3. WHOIS Lookup")
    print("4. HTTP Headers Checker")
    print("5. IP Locator")
    print("0. Exit")

    while True:
        try:
            choice = int(input("\nChoose a module (0-5): "))
            if choice == 1:
                ps.run()
            elif choice == 2:
                bf.run()
            elif choice == 3:
                wl.run()
            elif choice == 4:
                hc.run()    
            elif choice ==5:
                ip.run()    
            elif choice == 0:
                print("Exiting Toolkit. Goodbye!")
                break
            else:
                print("Invalid choice. Try again.")
        except ValueError:
            print("Please enter a valid number.")

if __name__ == "__main__":
    main()
