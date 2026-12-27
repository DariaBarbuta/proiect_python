import argparse
import time

from capture import open_socket, is_tcp, capture_one

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("-i", "--iface", help="intrerfata (ex: lo, eth0)")
    args=parser.parse_args()

    s=open_socket(args.iface)
    total=0
    tcp=0
    print("Captura de pachete TCP pornita. Ctrl+C pentru a opri.")

    try:
        while True:
            ts, raw=capture_one(s)
            total+=1
            if is_tcp(raw):
                tcp+=1
                ora=time.strftime("%H:%M:%S", time.localtime(ts))
                print(f"[{ora}] Pachet TCP capturat: {len(raw)} bytes")
    except KeyboardInterrupt:
        pass
    finally:
        s.close()

    print(f"\nTotal pachete capturate: {total}")
    print(f"Pachete TCP: {tcp}")


if __name__=="__main__":
    main()