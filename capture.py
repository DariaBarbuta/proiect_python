import socket
import time

def open_socket(interface=None):
    s=socket.socket(socket.AF_PACKET, socket.SOCK_RAW, socket.ntohs(3))
    s.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, 8*1024*1024)
    if interface:
        s.bind((interface, 0))
    return s

def is_tcp(raw):
    return len(raw) >= 34 and raw[12:14] == b'\x08\x00' and raw[23] == 6

def capture_one(s):
    raw, addr=s.recvfrom(65535)
    pkttype = addr[2]
    return time.time(), raw, pkttype


