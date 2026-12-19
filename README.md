# Network Security Monitor

A beginner-friendly Python cybersecurity portfolio project that demonstrates device registration, basic input validation, data structures, loops, conditional logic, and functions.

## Features

- Register a device with a name, IP address, and port.
- Validate IP address format and port range.
- Inspect a predefined list of ports against a review watchlist.
- Display an inventory of devices registered during the current session.
- Navigate the program through a simple command-line menu.

## Requirements

- Python 3.8 or newer
- No third-party packages required

## How to Run

1. Download or clone this repository.
2. Open the project folder in Visual Studio Code.
3. Open the integrated terminal.
4. Run:

   ```bash
   python network_monitor.py
   ```

## Example Workflow

1. Choose `1` to register a device.
2. Enter a device name, valid IP address, and port.
3. Choose `2` to inspect the demonstration port list.
4. Choose `3` to view registered devices.
5. Choose `4` to exit.

## Project Structure

```text
network-security-monitor/
├── network_monitor.py
├── README.md
└── .gitignore
```

## Concepts Demonstrated

- Variables and user input
- Strings and integers
- Lists, sets, and dictionaries
- `if` / `elif` / `else` statements
- `for` and `while` loops
- Functions and return values
- Input validation and exception handling
- Python's built-in `ipaddress` module

## Important Security Disclaimer

This is an educational demonstration, not a live network scanner or intrusion detection system. It does not capture packets, connect to devices, or determine whether a port is malicious. A port on the watchlist is only a prompt for further investigation; port numbers alone do not establish malicious activity.

Only monitor networks and systems you own or have explicit permission to assess.

## Planned Improvements

- Read connection records from a sample log file.
- Detect repeated connection attempts.
- Add timestamps and protocol information to log entries.
- Export device inventory and alerts to a report.
- Add automated tests for input validation and detection logic.

## Author

Yaw Bandoh  
Cybersecurity Student
