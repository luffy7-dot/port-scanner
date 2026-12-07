import socket

DEFAULT_TIMEOUT = 3.0

def grab_banner(host, port, timeout=DEFAULT_TIMEOUT):
    """Connect and read the greeting a service volunteers. None if silent."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
            client.settimeout(timeout)
            client.connect((host, port))
            data = client.recv(1024)
    except socket.timeout:
        return None
    except ConnectionRefusedError:
        return None
    except OSError:
        return None
    if not data:
        return None
    return data.decode(errors="replace").strip()

if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Grab one service banner.")
    parser.add_argument("--host", required=True)
    parser.add_argument("--port", type=int, default=22)
    args = parser.parse_args()

    banner = grab_banner(args.host, args.port)
    if banner:
        print(f"Banner from {args.host}:{args.port}:")
        print(" " + banner)
    else:
        print(f"No banner from {args.host}:{args.port} ""(silent, closed, or a protocol that waits for you).")