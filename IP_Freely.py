#!/usr/bin/env python3
import sys
import subprocess
import platform
import time


def ip_to_int(ip):
    a, b, c, d = map(int, ip.split("."))
    return (a << 24) | (b << 16) | (c << 8) | d


def int_to_ip(n):
    return ".".join(str((n >> shift) & 0xFF) for shift in (24, 16, 8, 0))


def cidr_to_host_range(cidr):
    try:
        ip_str, prefix_str = cidr.split("/")
        prefix = int(prefix_str)
    except ValueError:
        raise ValueError("CIDR must look like 192.168.1.0/24")

    if prefix < 0 or prefix > 32:
        raise ValueError("Prefix length must be between 0 and 32")

    ip_int = ip_to_int(ip_str)
    mask = (0xFFFFFFFF << (32 - prefix)) & 0xFFFFFFFF
    network = ip_int & mask
    broadcast = network | (~mask & 0xFFFFFFFF)

    # valid hosts are between network+1 and broadcast-1
    first_host = network + 1
    last_host = broadcast - 1

    # handle /31 and /32 (no usable hosts)
    if first_host > last_host:
        return []

    return [int_to_ip(i) for i in range(first_host, last_host + 1)]


def build_ping_command(ip):
    return ["ping", "-c", "1", "-W", "1", ip]



def ping_host(ip):
    cmd = build_ping_command(ip)

    try:
        start = time.time()
        result = subprocess.run(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        end = time.time()
        elapsed_ms = int((end - start) * 1000)

        if result.returncode == 0:
            return "UP", f"{elapsed_ms}ms"
        else:
            msg = result.stderr.strip() or "No response"
            return "DOWN", msg

    except Exception as e:
        return "ERROR", str(e)


def scan_network(cidr):
    try:
        hosts = cidr_to_host_range(cidr)
    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)

    print(f"\nScanning network {cidr}...\n")

    up_count = 0
    down_count = 0
    error_count = 0

    for ip in hosts:
        status, message = ping_host(ip)
        print(f"{ip} - {status} ({message})")

        if status == "UP":
            up_count += 1
        elif status == "DOWN":
            down_count += 1
        else:
            error_count += 1

    print("\nScan complete. "
          f"Found {up_count} active hosts, {down_count} down, {error_count} error(s)")


def main():
    if len(sys.argv) != 2:
        print("Usage: python ip_freely.py <CIDR>")
        print("Example: python ip_freely.py 192.168.1.0/24")
        sys.exit(1)

    cidr = sys.argv[1]
    scan_network(cidr)


if __name__ == "__main__":
    main()
