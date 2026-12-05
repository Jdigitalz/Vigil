import socket


def discovery_mode(ipaddress):
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.bind((ipaddress, 55445))

    while True:
        data, address = s.recvfrom(11)
        if data.decode() == "VIGIL_AWAKE":
            s.sendto(b"VIGIL_ALIVE", address)
            break

discovery_mode("127.0.0.1")
