import socket
import struct

METHODS =(b"GET ", b"POST ", b"PUT ", b"DELETE ", b"HEAD ", b"OPTIONS ", b"PATCH ")

def parse_ethernet(raw):
    eth_type=struct.unpack("!H", raw[12:14])[0]
    return eth_type, raw[14:]

def parse_ip(data):
    header_length=(data[0] & 0x0F)*4
    protocol=data[9]
    src_ip=socket.inet_ntoa(data[12:16])
    dst_ip=socket.inet_ntoa(data[16:20])
    return protocol, src_ip, dst_ip, data[header_length:]

def parse_tcp(segment):
    src_port, dst_port, seq = struct.unpack("!HHL", segment[:8])
    offset_flags = struct.unpack("!H", segment[12:14])[0]
    header_len = (offset_flags >> 12) * 4
    flags = offset_flags & 0x3F
    return src_port, dst_port, seq, flags, segment[header_len:]

def parse_http_request(payload):
    if not payload.startswith(METHODS):
        return None

    head, _, body=payload.partition(b"\r\n\r\n")
    lines=head.decode("latin-1").split("\r\n")

    parts=lines[0].split(" ")
    if len(parts) != 3:
        return None
    method, path, version=parts

    headers={}
    for line in lines[1:]:
        if ": " in line:
            name,value=line.split(": ", 1)
            headers[name]=value
    return {
        "method": method,
        "url" : headers.get("Host", "") + path,
        "version": version,
        "headers": headers,
        "body": body
    }


        