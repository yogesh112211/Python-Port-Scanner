#!/usr/bin/env python3

import ipaddress
import socket


def get_target_ip():
    """Ask for an IPv4 address and check its format."""
    while True:
        target = input("Enter the target IPv4 address: ").strip()

        try:
            ipaddress.IPv4Address(target)
            return target
        except ipaddress.AddressValueError:
            print("That does not look like a valid IPv4 address. Try again.")


def get_port():
    """Ask for a port number between 1 and 65535."""
    while True:
        value = input("Enter the port number (1-65535): ").strip()

        try:
            port = int(value)
            if 1 <= port <= 65535:
                return port
            print("Port must be between 1 and 65535.")
        except ValueError:
            print("Please enter a number, for example 80 or 443.")


def check_port(target, port):
    """Try to make a TCP connection to the selected port."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(2)
            result = sock.connect_ex((target, port))

        if result == 0:
            print(f"[OPEN]   {target}:{port}")
        else:
            print(f"[CLOSED or FILTERED] {target}:{port}")

    except socket.timeout:
        print(f"[TIMEOUT] No response from {target}:{port}")
    except OSError as error:
        print(f"[ERROR] Could not check {target}:{port} - {error}")


def main():
    print("Simple Python Port Scanner")
    print("--------------------------")
    print("Use this only on your own device or a system you have permission to test.\n")

    target = get_target_ip()
    port = get_port()

    print("\nChecking port...")
    check_port(target, port)


if __name__ == "__main__":
    main()
