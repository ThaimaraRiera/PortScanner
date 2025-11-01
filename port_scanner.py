import socket
import ipaddress
from common_ports import COMMON_PORTS
import re

def _looks_like_ip(s):
    return bool(re.fullmatch(r"\d+\.\d+\.\d+\.\d+", s))

def get_open_ports(target, port_range, verbose=False):
    if _looks_like_ip(target):
        try:
            ipaddress.ip_address(target)
            ip = target
        except ValueError:
            return "Error: Invalid IP address"
    else:
        try:
            ip = socket.gethostbyname(target)
        except socket.gaierror:
            return "Error: Invalid hostname"
        try:
            ipaddress.ip_address(ip)
        except ValueError:
            return "Error: Invalid IP address"


    start, end = int(port_range[0]), int(port_range[1])
    if start > end:
        start, end = end, start

    open_ports = []
    for port in range(start, end + 1):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5)
        result = s.connect_ex((ip, port))
        s.close()
        if result == 0:
            open_ports.append(port)

    if verbose:
        lines = []
        lines.append(f"Open ports for {target} ({ip})")
        lines.append("PORT     SERVICE")
        for p in open_ports:
            service = COMMON_PORTS.get(p, "")
            lines.append(f"{p:<8}{service}")
        return "\n".join(lines)

    return open_ports

if __name__ == "__main__":
    print(get_open_ports("scanme.nmap.org", [20, 80], True))
