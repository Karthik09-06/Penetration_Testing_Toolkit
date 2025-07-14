# 🔐 Penetration Testing Toolkit (CodTech Internship - Task 3)

**COMPANY**: CODTECH IT SOLUTIONS  
**NAME**: SACHINDORE P  
**INTERN ID**: CT06DG1111  
**DOMAIN**: CYBER SECURITY AND ETHICAL HACKING  
**DURATION**: 6 WEEKS  
**MENTOR**: NEELA SANTHOSH

---

## 📌 Objective

Developed a modular **Python-based Penetration Testing Toolkit** that performs multiple security assessments from a single command-line interface.

Built as part of the **CodTech Internship – Task 3** using:

- `requests` – for web requests  
- `selenium` – for browser-based login brute forcing  
- `socket` – for port scanning  
- `whois` – for domain info lookups  
- `ip-api.com` – for geolocation  

---

## ⚙️ Features

- ✅ **Port Scanner** – Scans commonly used ports on any IP/domain  
- ✅ **Brute Force Tester** – Attempts password brute-force on login forms  
- ✅ **WHOIS Lookup** – Retrieves domain registration details  
- ✅ **HTTP Headers Checker** – Displays server response headers  
- ✅ **IP Locator** – Detects & geolocates IP addresses (auto-detect supported)  
- ✅ **Wordlist Support** – Uses common passwords for brute-forcing  
- ✅ **Simple CLI Menu** – Interactive and beginner-friendly  
- ✅ **Error Handling** – Handles failures gracefully  

---

## 📁 Project Structure

```
penetration_toolkit/
├── main.py                  # CLI launcher for the toolkit
├── modules/
│   ├── port_scanner.py       # Port scan logic
│   ├── brute_forcer.py       # Login brute-forcer (Selenium)
│   ├── whois_lookup.py       # Domain WHOIS info
│   ├── headers_checker.py    # HTTP header grabber
│   └── ip_locator.py         # IP geo-tracker
├── wordlists/
│   └── common_passwords.txt  # Wordlist for brute-force
└── README.md                # Project documentation
```

---

## 🚀 How to Run

### 1. Clone the Repository

```bash
git clone https://github.com/Sachindore1/penetration_toolkit.git
cd penetration_toolkit
```

### 2. Install Required Libraries

```bash
pip install requests selenium python-whois
```

⚠️ Make sure you have **Chrome** and the matching **ChromeDriver** installed and added to your system PATH.

### 3. Launch the Toolkit

```bash
python main.py
```

---

## 💻 Toolkit CLI Preview

```
--- Penetration Testing Toolkit ---
1. Port Scanner
2. Brute Forcer
3. WHOIS Lookup
4. HTTP Headers Checker
5. IP Locator
0. Exit
```

![Menu Screenshot](https://github.com/user-attachments/assets/15da2100-a4e7-4283-bc46-533d89eac0a9)

---

## 🧪 Feature Outputs

### 🔹 Option 1: Port Scanner

Scans well-known ports on a target IP/domain.

![Port Scanner Output](https://github.com/user-attachments/assets/940fcb98-1b16-4326-90b1-fabdf4367c32)

---

### 🔹 Option 2: Brute Forcer

Brute-forces login form using `Selenium` and a password list.

![Brute Force Output](https://github.com/user-attachments/assets/58f63caa-25c1-4da6-af5c-072c5a6184a2)

---

### 🔹 Option 3: WHOIS Lookup

Fetches registration and expiry info about domains.

![WHOIS Output](https://github.com/user-attachments/assets/8f9ac16d-63e5-4024-8ee8-a1e40c1a93b1)

---

### 🔹 Option 4: HTTP Headers Checker

Displays the HTTP headers returned by a given web server.

![HTTP Headers Output](https://github.com/user-attachments/assets/5edf674d-7f96-4da5-9c91-d5b295191fca)

---

### 🔹 Option 5: IP Locator

Detects and maps IP address to real-world geolocation using IP-API.

![IP Locator Output](https://github.com/user-attachments/assets/621a0f32-f4bd-44f4-acc4-dc6ad8fd5bf4)

---

## 📂 Sample Wordlist

```
admin
123456
password
qwerty
Password123
letmein
iloveyou
welcome
000000
```

---

## 🛡️ Legal & Ethical Use

> ⚠️ This toolkit is strictly for **educational and authorized testing purposes only**.

You **must not** use this on real-world systems without **explicit permission**, as it may violate legal or ethical boundaries.

---

## ✅ Internship Summary

- **Internship Provider**: CodTech  
- **Task Name**: Penetration Testing Toolkit  
- **Intern**: Sachin Doré  
- **Tools Used**: Python, Requests, Selenium, WHOIS  
- **Status**: ✅ Completed  

---

## ✍️ Author

**Sachin Dore P**  
🎓 MCA (ISMS), Jain University  
🔗 GitHub: [github.com/Sachindore1](https://github.com/Sachindore1)  
🔗 LinkedIn: [linkedin.com/in/sachindore](https://linkedin.com/in/sachindore)

---
