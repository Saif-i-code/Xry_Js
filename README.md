# JS Sensitive Data Scanner (Xry_js)

A fast and colorful Python script designed for penetration testers and security researchers. This tool automatically scans any given website, extracts all included JavaScript files, and searches them for sensitive information such as API keys, secrets, tokens, and hardcoded passwords.

## 🚀 Features

*   **Automated JS Extraction:** Automatically finds and downloads all JavaScript files linked in a webpage.
*   **Sensitive Data Hunting:** Scans JS files against a comprehensive list of sensitive keywords (e.g., `api_key`, `jwt`, `db`, `password`, `aws`).
*   **User-Agent Randomization:** Uses random, real-world User-Agents for every request to bypass basic WAF and bot protections.
*   **Authenticated Scanning:** Supports optional Session (Cookie) input to scan pages and JS files that require a logged-in state.
*   **Beautiful UI:** Utilizes the `rich` library for a stunning, colorful, and interactive command-line experience with loading spinners.

## 🛠️ Prerequisites

Make sure you have Python 3 installed. You will also need to install the required libraries.

## 📥 Installation

1. Clone this repository or download the files.
2. Install the required Python packages using `pip`:

```bash
pip install -r requirements.txt
```

## 🎯 Usage

Run the script from your terminal:

```bash
python Xry_js.py
```

1.  **Your link:** Enter the target URL (e.g., `https://example.com`).
2.  **Your session (Cookie):** *(Optional)* Paste your session cookie if you need to scan authenticated areas. If not needed, just press `Enter` to skip.

## ⚠️ Disclaimer

This tool is intended for educational purposes and authorized security testing (Bug Bounty, Penetration Testing) only. The developer (Saif Ali) is not responsible for any misuse or illegal activities. Always ensure you have permission to scan the target.

## 👤 Developer

*   **Saif Ali**
