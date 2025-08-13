from scanner import PortScanner

scanner = PortScanner("172.30.89.29", (20, 1024))
print(f"Open ports: {scanner.open_ports}")
