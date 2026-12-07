import socket
import struct
from rich.console import Console
from rich.text import Text


VIGIL_PORT = 55445
AWAKE_PING = b"VIGIL_AWAKE"
AWAKE_RSP = b"VIGIL_ALIVE"


console = Console()

def udp_send(socket, target, data):
    s = socket
    data_buffer = struct.pack("!Q", len(data))
    s.sendto(data_buffer, target)
    s.sendto(data, target)


def udp_recv(socket):
    s = socket
    data_len = struct.unpack("!Q", s.recvfrom(8)[0])
    data, addr = s.recvfrom(data_len[0])
    return data, addr


def awake_ping(ipaddress):
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.settimeout(3)
    target = (ipaddress, VIGIL_PORT)
    try:
        udp_send(s, target, AWAKE_PING)
        data, addr = udp_recv(s)
        if data.decode() == "VIGIL_ALIVE":
            return "SERVER_ALIVE"
    except socket.timeout:
        return "SERVER_TIMEOUT"


def awake_sweep(agent_list):
    HOSTS_ALIVE = 0
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.settimeout(3)
    for agent in agent_list:
        output = awake_ping(agent.get_ip())
        if output == "SERVER_ALIVE":
            HOSTS_ALIVE += 1
            agent.set_status(Text("online", style="green"))
        else:
            agent.set_status(Text("offline", style="red"))

    if HOSTS_ALIVE > 0:
        return Text(f"{HOSTS_ALIVE}", style="green")
    else:
        return Text(f"{HOSTS_ALIVE}", style="red")
