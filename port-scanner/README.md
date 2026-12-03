# Port Scanner

A lightweight TCP port scanner developed using Python to identify open and closed ports on a target host. The project demonstrates basic network scanning concepts using socket programming and provides readable results through a command-line interface.

## Features

- **TCP Port Scanning:** Checks the availability of multiple TCP ports on a target host.
- **Custom Port Selection:** Allows users to specify individual ports or a list of ports to scan.
- **Timeout Configuration:** Supports custom connection timeouts for scanning.
- **Service Identification:** Recognizes common services such as FTP, SSH, HTTP, HTTPS, DNS and MySQL using well-known port numbers.
- **Readable Output:** Displays port numbers, their status and associated service names in an aligned table.
- **Scan Summary:** Reports the total number of open ports and the time taken to complete the scan.
- **Input Validation:** Handles invalid port numbers and empty port lists with appropriate error messages.

## Getting Started

Clone the repository:

```bash
git clone <repository-url>
cd port-scanner
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

## Usage

Run the scanner with the default list of well-known ports:

```bash
python main.py --host 127.0.0.1
```

Scan specific ports:

```bash
python main.py --host 127.0.0.1 --ports 22,80,443
```

Set a custom connection timeout:

```bash
python main.py --host 127.0.0.1 --timeout 2
```

## Output

The scanner displays an organized table containing:
- Port number
- Port status (open/closed)
- Identified service
- Total open ports
- Scan execution time

## Technologies Used

- Python
- Socket Programming
- Argparse
- Git & GitHub
- Ruff

## Ethical Use

This tool is intended for scanning only:
- Your own lab environment.
- Your own machine.
- `scanme.nmap.org` only.

Use this tool responsibly and only for authorized security testing.