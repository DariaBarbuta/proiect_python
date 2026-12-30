def matches(req, methods, src, dst):
    if methods and req["method"] not in methods:
        return False
    if src and req["src_ip"] not in src:
        return False
    if dst and req["dst_ip"] not in dst:
        return False
    return True
