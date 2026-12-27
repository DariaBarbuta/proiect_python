import time 

COLORS={
    "GET":"\033[92m", #verde
    "POST": "\033[93m", #galben
    "DELETE": "\033[91m", #rosu
    "PUT": "\033[94m", #albastru
    "HEAD": "\033[96m",     # cyan
    "OPTIONS": "\033[95m",  # mov
    "PATCH": "\033[97m",    # alb
}

RESET = "\033[0m"

def print_header():
    print(f"{'ID':<5} {'Ora':<10} {'Destinatie':<23} {'Metoda':<9}URL:")
    print("-" *90)


def print_request(req):
    ora = time.strftime("%H:%M:%S", time.localtime(req["ts"]))
    src = f"{req['src_ip']}:{req['src_port']}"
    dst = f"{req['dst_ip']}:{req['dst_port']}"
    url = req["url"][:40]

    method = f"{req['method']:<9}"
    color = COLORS.get(req["method"], "")

    print(f"{req['id']:<5}{ora:<10}{src:<23}{dst:<23}{color}{method}{RESET}{url}")