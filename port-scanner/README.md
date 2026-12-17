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
- **Multithreaded Scanning:** Uses `ThreadPoolExecutor` to scan multiple ports concurrently with a fixed pool of reusable worker threads.
- **Configurable Workers:** Allows users to control the maximum number of concurrent workers using the `--max-workers` option (1–200).
- **Efficient Result Collection:** Uses `as_completed()` to collect completed scanning tasks and sorts the final results by port number.
- **Resource Management:** Automatically manages worker thread cleanup using the executor's context manager.
- **Thread Safety:** Uses `threading.Lock()` to protect shared results during manual multithreaded port scanning.
- **Thread-Safe Queue:** Demonstrates `queue.Queue()` for safely collecting results from multiple worker threads without manually managing locks.
- **Race Condition Demonstration:** Includes `race_demo.py` to demonstrate lost updates in an unprotected shared counter and how a Lock prevents them.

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

### 1. Port Scanning

Scan a host:

```bash
python main.py --host 127.0.0.1
```

Scan specific ports:

```bash
python main.py --host 127.0.0.1 --ports 80,443,9999
```

Configure the connection timeout:

```bash
python main.py --host 127.0.0.1 --timeout 2
```

### 2. Multithreaded Port Scanning

The scanner uses a thread pool to check multiple ports simultaneously.

Set the maximum number of workers:

```bash
python main.py --host 127.0.0.1 --max-workers 20
```

Run with different worker counts:

```bash
python main.py --host 127.0.0.1 --max-workers 5
python main.py --host 127.0.0.1 --max-workers 50
python main.py --host 127.0.0.1 --max-workers 200
```

The default worker count is 50 if `--max-workers` is not specified.

The accepted range is 1–200. Values outside this range are rejected with an error message and exit code 2.

**Example Output:**

```text
Scanning 127.0.0.1 on 12 ports...
   Port  Status        Service
    21  closed        FTP
    22  closed        SSH
    23  closed        Telnet
    25  closed        SMTP
    53  closed        DNS
    80  closed        HTTP
   110  closed        POP3
   143  closed        IMAP
   443  closed        HTTPS
   445  closed        SMB
  3306  closed        MySQL
  3389  closed        RDP
0 of 12 ports are open (scan took 0.0011 seconds)
```

The output shows the port status, associated service and total scanning time. Actual results and execution time depend on the target host and network conditions.

### 3. Banner Grabbing

Retrieve the service banner from a specific port:

```bash
python banner.py --host scanme.nmap.org --port 22
```

**Example Output:**

```text
Banner from scanme.nmap.org:22:
  SSH-2.0-OpenSSH_9.6p1 Ubuntu-3ubuntu13.4
```

Test a port that does not send an immediate banner:

```bash
python banner.py --host scanme.nmap.org --port 80
```

**Example Output:**

```text
No banner from scanme.nmap.org:80 (silent, closed, or a protocol that waits for you).
```

The banner grabber uses a 3-second timeout and handles connection errors, silent services, and empty responses without crashing.

### 4. Thread Safety: Locks and Queues

This section demonstrates race conditions, lost updates, and different approaches to safely handling shared data across multiple threads.

**Race Condition Demonstration**

Run the counter experiment:

```bash
python race_demo.py
```

The program creates 10 threads, each performing 100,000 counter increments.

**Example Output:**

```text
expected: 1000000
unsafe:   (variable result)
with lock: 1000000
```

The unsafe counter may produce fewer increments due to race conditions and lost updates. The result can vary depending on thread scheduling and the Python execution environment.

The locked counter consistently produces the expected result of 1,000,000.

**Lock-Based Thread Safety**

The `scan_ports_threads()` function uses `threading.Lock()` to protect the shared results list.

- Multiple threads check ports concurrently.
- A Lock protects the shared list during result insertion.
- Network operations happen outside the critical section to avoid unnecessary waiting.
- Results are sorted by port number after all threads finish.

**Queue-Based Thread Safety**

The `scan_ports_threads_queue()` function uses Python's `queue.Queue()` to collect results safely.

- Multiple worker threads add results using `put()`.
- The main thread collects results using `get()`.
- The queue handles synchronization internally.
- Results are sorted before being returned.

Both implementations demonstrate thread-safe result collection without changing the production scanning workflow.

**ThreadPoolExecutor Result Collection**

The production `scan_ports()` function uses `ThreadPoolExecutor` and `as_completed()`.

Worker threads execute port checks and return results through Future objects. The main thread collects completed results and updates the shared results list.

Since only the main thread modifies the results list, an additional Lock is not required for result collection.

### Error Handling and Resource Management

- Uses specific exception handling for timeout and permission errors.
- Handles unexpected network failures using OSError.
- Uses with statements for automatic socket cleanup.
- Prevents individual connection failures from interrupting the scanning process.
- Banner grabbing returns None instead of crashing when a connection fails or no data is received.
- Follows the Python exception hierarchy by handling specific exceptions before general exceptions.
- Uses a ThreadPoolExecutor context manager to ensure worker threads are properly shut down after scanning.
- Collects task results through Future objects and handles completion using as_completed().

### HTTP Banner Grabbing

- Added an optional `--http` flag to send an HTTP GET request instead of waiting for a service banner.
- Retrieves and displays HTTP response headers, including server information and status codes.
- Supports testing against a local HTTP server and external HTTP websites.
- Demonstrates the importance of the HTTP `Host` header through request testing.
- Plain HTTP requests do not support HTTPS/TLS connections.

**Usage:**

Normal banner grabbing:

```bash
python banner.py --host scanme.nmap.org --port 22
```

HTTP banner grabbing:

```bash
python banner.py --host example.com --port 80 --http
```

Local HTTP server testing:

Terminal 1:

```bash
python -m http.server 8000
```

Terminal 2:

```bash
python banner.py --host 127.0.0.1 --port 8000 --http
```

## Exit Codes

The scanner uses the following exit codes:

| Exit Code | Meaning |
|-----------|---------|
| 0 | Scan completed and at least one open port was found. |
| 1 | Scan completed but no open ports were found. |
| 2 | Invalid input or incorrect arguments. |
| 130 | Scan interrupted by Ctrl+C. Partial results are printed. |

### Scanning Multiple Targets

The port scanner supports scanning multiple targets in a single command. Targets can be individual IP addresses, CIDR networks, dash-separated IP ranges, or hostnames.

**Supported target formats:**

- Single IP: `127.0.0.1`
- CIDR network: `192.168.1.0/30`
- IP range: `10.0.0.1-10.0.0.5`
- Hostname: `scanme.nmap.org`
- Multiple targets: `127.0.0.1,192.168.1.0/30,scanme.nmap.org`

**Example – Scan a subnet:**

```bash
python main.py --targets "127.0.0.0/28" --ports 22,80,443 --max-workers 20
```

**Example – Scan multiple targets:**

```bash
python main.py --targets "127.0.0.1,127.0.0.2" --ports 22,80 --max-workers 20
```

**Example – Save individual reports:**

```bash
python main.py --targets "127.0.0.1,127.0.0.2" --ports 22,80 --json --csv
```

Each target gets its own scan results and report files.

### Scan Cost Calculation

Before scanning, the tool calculates the total number of connection attempts.

**Formula:**

`Total connections = Number of targets × Number of ports`

The approximate timeout-work is:

`Timeout-work = Targets × Ports × Timeout`

For example:

- `/28` network = 14 usable IP addresses.
- Number of ports = 1.
- Timeout = 1 second.
- Total connection attempts = 14.

A `/24` network contains 254 usable IPv4 addresses and would attempt 254 connections when scanning one port.

Large scans display a warning before scanning begins. Actual scan duration depends on the timeout, number of workers, and network response times.

**Scanning policy:** Only scan your own machine, your own lab, `scanme.nmap.org` within its permitted scanning policy, or systems for which you have explicit written authorization.

## Technologies Used

- Python
- Socket Programming
- ThreadPoolExecutor
- concurrent.futures
- threading
- queue
- Argparse
- TCP Networking
- Git & GitHub
- Ruff

## Scanning policy and ethics

This tool performs active network scanning. It is built for learning and may ONLY be pointed at:
- your own machine (127.0.0.1)
- systems in your own lab that you own
- scanme.nmap.org (Nmap public practice host)

Do not scan systems you do not own or lack written permission to test. Keep worker counts low against shared targets. An open port is not an invitation - authorization is. Full authorization means getting it in writing BEFORE the first packet leaves your machine.

## Ethical Use

This tool is intended for scanning only:
- Your own lab environment.
- Your own machine.
- `scanme.nmap.org` only.

Use this tool responsibly and only for authorized security testing.