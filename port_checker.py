
import socket

print("=" * 40)
print("       PORT STATUS CHECKER")
print("=" * 40)

host = input("Enter host (127.0.0.1 or scanme.nmap.org): ")

if host not in ["127.0.0.1", "scanme.nmap.org"]:
    print("Only approved practice hosts are allowed.")
else:
    try:
        socket.gethostbyname(host)

        ports = input("Enter port or range (example: 80 or 20-25): ")

        if "-" in ports:
            start, end = map(int, ports.split("-"))
        else:
            start = end = int(ports)

        if start < 1 or end > 65535 or end < start or end - start >= 100:
            print("Invalid port range. Maximum 100 ports allowed.")

        else:
            for port in range(start, end + 1):
                s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                s.settimeout(1)

                result = s.connect_ex((host, port))

                if result == 0:
                    print(f"Port {port}: Open")
                else:
                    print(f"Port {port}: Closed")

                s.close()

    except (ValueError, socket.gaierror, OSError):
        print("Invalid input or host could not be reached.")

print("Port checking completed!")
