"""
Network Security Monitor
A beginner-friendly Python project for device registration and basic port
watchlist checks.

Author: Yaw Bandoh
Purpose: Cybersecurity learning portfolio project

Note:
This project does not scan live networks or prove that a device is malicious.
It checks a predefined list of ports for review and stores device details
only while the program is running.
"""

from ipaddress import ip_address


SUSPICIOUS_PORTS = {4444, 31337, 6667}
PORTS_TO_REVIEW = [80, 443, 22, 4444, 31337, 6667]


def get_valid_ip(prompt):
    """Ask for an IP address and validate its format."""
    while True:
        value = input(prompt).strip()
        try:
            ip_address(value)
            return value
        except ValueError:
            print("Invalid IP address. Please try again.")


def get_valid_port(prompt):
    """Ask for a valid TCP/UDP port number."""
    while True:
        value = input(prompt).strip()
        try:
            port = int(value)
            if 1 <= port <= 65535:
                return port
            print("Port must be between 1 and 65535.")
        except ValueError:
            print("Please enter a whole number.")


def register_device():
    """Collect device details and return them as a dictionary."""
    print("\n===== Device Registration =====")

    device_name = input("Enter device name: ").strip()
    while not device_name:
        print("Device name cannot be empty.")
        device_name = input("Enter device name: ").strip()

    device_ip = get_valid_ip("Enter device IP address: ")
    device_port = get_valid_port("Enter device port: ")

    device = {
        "name": device_name,
        "ip": device_ip,
        "port": device_port,
    }

    print("\n===== Device Information =====")
    print(f"Device: {device['name']}")
    print(f"IP Address: {device['ip']}")
    print(f"Port: {device['port']}")

    return device


def check_port(port):
    """Compare one port against the project's review watchlist."""
    print(f"Checking port {port}...")

    if port in SUSPICIOUS_PORTS:
        print("NOTICE: This port is on the review watchlist.")
        print("Investigate the service and connection context.")
    else:
        print("No match on this project's port watchlist.")


def inspect_ports():
    """Check each port in the predefined demonstration list."""
    print("\n===== PORT INSPECTION =====")
    for port in PORTS_TO_REVIEW:
        check_port(port)
        print("-" * 35)


def display_devices(devices):
    """Display all devices registered during this program session."""
    print("\n===== DEVICE INVENTORY =====")

    if not devices:
        print("No devices have been registered yet.")
        return

    for number, device in enumerate(devices, start=1):
        print(f"\nDevice #{number}")
        print(f"Name: {device['name']}")
        print(f"IP Address: {device['ip']}")
        print(f"Port: {device['port']}")

    print(f"\nTotal registered devices: {len(devices)}")


def main():
    """Run the interactive Network Security Monitor menu."""
    devices = []

    while True:
        print("\n" + "=" * 40)
        print("       NETWORK SECURITY MONITOR")
        print("=" * 40)
        print("1. Register a device")
        print("2. Inspect demonstration ports")
        print("3. View device inventory")
        print("4. Exit")

        choice = input("\nSelect an option (1-4): ").strip()

        if choice == "1":
            new_device = register_device()
            devices.append(new_device)
            print("\nDevice registered successfully.")

        elif choice == "2":
            inspect_ports()

        elif choice == "3":
            display_devices(devices)

        elif choice == "4":
            print("\nThank you for using Network Security Monitor.")
            break

        else:
            print("\nInvalid selection. Please choose 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
