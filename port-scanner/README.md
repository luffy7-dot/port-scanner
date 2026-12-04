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

1. Port Scanning

python main.py --host 127.0.0.1

Scan specific ports:

python main.py --host 127.0.0.1 --ports 80,443,9999

## Output

The scanner displays an organized table containing:
- Port number
- Port status (open/closed)
- Identified service
- Total open ports
- Scan execution time


2. Banner Grabbing

Retrieve the service banner:

python banner.py --host scanme.nmap.org --port 22

## Output

Banner from scanme.nmap.org:22:
  SSH-2.0-OpenSSH_9.6p1

Test a service that does not send an immediate banner:

python banner.py --host scanme.nmap.org --port 80

The program handles silent services, closed ports, and connection timeouts by returning None and displaying an appropriate message.



## Technologies Used

- Python
- Socket Programming
- Argparse
- TCP Networking
- Git & GitHub
- Ruff

## Ethical Use

This tool is intended for scanning only:
- Your own lab environment.
- Your own machine.
- `scanme.nmap.org` only.

Use this tool responsibly and only for authorized security testing.