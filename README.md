# Penetration Testing Toolkit

## Overview

A modular Python-based penetration testing toolkit designed to perform multiple security assessment tasks through a unified command-line interface. This toolkit enables basic reconnaissance, vulnerability checks, and information gathering for educational and authorized security testing environments.

---

## Features

* Port scanning for commonly used ports on target systems
* Login brute-force testing using automated browser interaction
* Domain WHOIS lookup for registration and ownership details
* HTTP headers inspection for server response analysis
* IP address geolocation and information lookup
* Wordlist support for password testing
* Interactive command-line interface
* Structured error handling and input validation

---

## Technology Stack

* Python
* Requests
* Selenium
* Socket
* Python-WHOIS

---

## Project Structure

```
penetration_toolkit/
├── main.py                  # CLI entry point
├── modules/
│   ├── port_scanner.py      # Port scanning functionality
│   ├── brute_forcer.py      # Login brute-force module
│   ├── whois_lookup.py      # WHOIS lookup module
│   ├── headers_checker.py   # HTTP headers analyzer
│   └── ip_locator.py        # IP geolocation module
├── wordlists/
│   └── common_passwords.txt # Password wordlist
└── README.md                # Project documentation
```

---

## Installation and Setup

### 1. Clone the Repository

```
git clone https://github.com/Karthik09-06/penetration_toolkit.git
cd penetration_toolkit
```

### 2. Install Dependencies

```
pip install requests selenium python-whois
```

Ensure Google Chrome and the matching ChromeDriver are installed and added to the system PATH for Selenium functionality.

### 3. Run the Toolkit

```
python main.py
```

---

## Modules Description

### Port Scanner

Scans commonly used ports on a given IP address or domain to identify open services.

### Brute Force Tester

Performs automated login attempts using a predefined password list through browser automation.

### WHOIS Lookup

Retrieves domain registration details including registrar, creation date, and expiry information.

### HTTP Headers Checker

Fetches and displays HTTP response headers from a target web server for security analysis.

### IP Locator

Provides geolocation and related information for a given IP address.

---

## Security and Ethical Use

This toolkit is intended strictly for educational purposes and authorized penetration testing. Users must obtain proper permission before testing any system or network. Unauthorized usage may violate legal and ethical standards.

---

## Author

Karthik G
MCA (Gen), Jain University

GitHub: https://github.com/Karthik09-06
LinkedIn: https://www.linkedin.com/in/karthik-g-44957a354/
