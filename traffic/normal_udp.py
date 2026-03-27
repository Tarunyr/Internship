from scapy.all import *
import time

def send_udp():
    pkt = IP(dst="10.0.0.3")/UDP(dport=5000)/Raw(load="UDP_TRAFFIC")
    while True:
        send(pkt, verbose=False)
        time.sleep(0.05)  # 20 packets/sec

if __name__ == "__main__":
    send_udp()
