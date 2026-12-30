import argparse
import time

from capture import open_socket, is_tcp, capture_one
from identification import parse_ethernet, parse_ip, parse_tcp, parse_http_request
from display import print_header, print_request

import ipaddress
from filters import matches


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("-i", "--iface", help="intrerfata (ex: lo, eth0)")
    parser.add_argument("--method", nargs="+", default=[], help="filtrare dupa metoda HTTP (ex: GET, POST)")
    parser.add_argument("--src", nargs="+", default=[],help="IP sursa (ex:127.0.0.1)")
    parser.add_argument("--dest", nargs="+", default=[], help="IP destinatie")
    args=parser.parse_args()
    methods=[m.upper() for m in args.method]
    try:
        for ip in args.src+args.dest:
            ipaddress.ip_address(ip)
    except ValueError as e:
        parser.error(f"IP invalid: {e}")


    s=open_socket(args.iface)
    total=0
    tcp=0
    http=0
    print("Captura de pachete TCP pornita. Ctrl+C pentru a opri.")

    try:
        while True:
            ts, raw, pkttype=capture_one(s)
            total+=1
            if pkttype == 4 and args.iface == "lo":
                continue
            if not is_tcp(raw):
                continue
            tcp+=1

            _, ip_data=parse_ethernet(raw)
            protocol, src_ip, dst_ip, tcp_data = parse_ip(ip_data)
            if protocol != 6:
                continue
            src_port, dst_port, seq, flags, payload = parse_tcp(tcp_data)
            http_request=parse_http_request(payload)

            if http_request:
                http_request["src_ip"] = src_ip
                http_request["dst_ip"] = dst_ip
                if not matches(http_request, methods, args.src, args.dest):
                    continue
                http+=1
                http_request["id"] = http
                http_request["ts"] = ts
                http_request["src_ip"] = src_ip
                http_request["src_port"] = src_port
                http_request["dst_ip"] = dst_ip
                http_request["dst_port"] = dst_port
                http_request["seq"] = seq
                http_request["flags"] = flags
                print_request(http_request)
    except KeyboardInterrupt:
        pass
    finally:
        s.close()

    print(f"\nTotal pachete capturate: {total}")
    print(f"Pachete TCP: {tcp}")
    print(f"Request-uri HTTP: {http}")


if __name__=="__main__":
    main()