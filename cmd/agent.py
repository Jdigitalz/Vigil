import os
import json
import struct
import socket
import subprocess as sb
import hashlib

# inital configuration changes with installer
VIGIL_PORT = 55445
VIGIL_CONTROLLER_IP = "192.168.1.120"
LOCAL_IP = "127.0.0.1"

# vigil ping flags

AWAKE_PING = "VIGIL_AWAKE"
AWAKE_RSP = "VIGIL_ALIVE"

# development purposes only, much more secure way to store hash will be implemented
# password1234 sha256
os.environ["VIGIL_AUTH"] = "b9c950640e1b3740e98acb93e669c65766f6670dd1609ba91ff41052ba48c6f3"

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


def monitor_mode():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.bind((LOCAL_IP, VIGIL_PORT))
    while True:
        output, addr = udp_recv(s)
        if output.decode() == AWAKE_PING:
            udp_send(s, addr, AWAKE_RSP.encode())



def main():
    monitor_mode()


if __name__ == "__main__":
    main()
