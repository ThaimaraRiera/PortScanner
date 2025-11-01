from port_scanner import get_open_ports

if __name__ == '__main__':
    print(get_open_ports("www.stackoverflow.com", [79, 82]))
    print(get_open_ports("scanme.nmap.org", [20, 80], True))
