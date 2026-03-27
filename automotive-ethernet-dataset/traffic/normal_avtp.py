from scapy.all import *
import time

def send_avtp():
    pkt = Ether(dst="ff:ff:ff:ff:ff:ff") / Raw(load="AVTP_TRAFFIC")
    while True:
        sendp(pkt, iface="h1-eth0", verbose=False)
        time.sleep(0.01)  # 100 packets/sec

if __name__ == "__main__":
    send_avtp()
