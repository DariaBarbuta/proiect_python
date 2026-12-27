import argparse
import time

from capture import open_socket, is_tcp, capture_one
from identification import parse_ethernet, parse_ip, parse_tcp, parse_http_request
from display import print_header, print_request

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("-i", "--iface", help="intrerfata (ex: lo, eth0)")
    args=parser.parse_args()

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