# Python Port Scanner

A small beginner-level Python project that checks whether one TCP port is accepting connections on an IPv4 address.

I made this project to understand how Python sockets work and how a basic port check is done.

## What it does

- Takes an IPv4 address from the user.
- Takes one port number (1 to 65535).
- Tries to connect to that port using TCP.
- Prints whether the port is open, closed/filtered, or did not respond in time.
- Checks the input so invalid IP addresses and port numbers can be corrected.

## Requirements

- Python 3
- No extra Python packages are needed. The project uses Python's built-in `socket` and `ipaddress` modules.

## How to run

1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Run:

```bash
python port_scanner.py
```

On some systems, use `python3` instead:

```bash
python3 port_scanner.py
```

## Example

```text
Simple Python Port Scanner
--------------------------
Use this only on your own device or a system you have permission to test.

Enter the target IPv4 address: 127.0.0.1
Enter the port number (1-65535): 80

Checking port...
[CLOSED or FILTERED] 127.0.0.1:80
```

The result above is only an example. Your result depends on whether a service is listening on the selected port.

## How the code works

1. `get_target_ip()` asks for an IPv4 address and checks its format with `ipaddress.IPv4Address`.
2. `get_port()` checks that the port is a number in the valid range.
3. `check_port()` creates a TCP socket and uses `connect_ex()` to try the connection.
4. A return value of `0` means the connection succeeded. Other return values mean the connection could not be made.
5. `settimeout(2)` stops the program from waiting too long for a response.
6. `with` makes sure the socket is closed after the check.

## Important notes

- This checks one TCP port only. It does not scan a range of ports.
- A closed/filtered result does not always prove that a port is closed. A firewall or network issue can also prevent a connection.
- This is a basic learning project, not a professional network scanner.
- Only scan devices and networks that you own or have clear permission to test.

## Project structure

```text
Python-Port-Scanner/
├── port_scanner.py
└── README.md
```

## Possible improvements

Some ideas to try later:
- Check a range of ports.
- Add command-line arguments.
- Save scan results to a text file.
