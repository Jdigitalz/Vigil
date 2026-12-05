import socket
from rich.console import Console
from rich.text import Text


VIGIL_PORT = 55445
AWAKE_PING = b"VIGIL_AWAKE"
AWAKE_RSP = b"VIGIL_ALIVE"

def awake_ping(ipaddress):
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.settimeout(3)
    target = (ipaddress, VIGIL_PORT)
    try:
        s.sendto(AWAKE_PING, target)
        data, addr = s.recvfrom(len(AWAKE_RSP))
        if data.decode() == "VIGIL_ALIVE":
            return "SERVER_ALIVE"
    except socket.timeout:
        return "SERVER_TIMEOUT"


def awake_sweep(iplist):
    HOSTS_ALIVE = 0
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.settimeout(3)
    for address in iplist:
        output = awake_ping(address)
        if output == "SERVER_ALIVE":
            HOSTS_ALIVE += 1
    if HOSTS_ALIVE > 0:
        return Text(f"{HOSTS_ALIVE}", style="green")
    else:
        return Text(f"{HOSTS_ALIVE}", style="red")
