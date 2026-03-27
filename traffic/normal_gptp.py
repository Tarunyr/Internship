from scapy.all import *
import time

def send_gptp():
    pkt = Ether(dst="ff:ff:ff:ff:ff:ff") / Raw(load="GPTP_TRAFFIC")
    while True:
        sendp(pkt, iface="h2-eth0", verbose=False)
        time.sleep(0.02)  # 50 packets/sec

if __name__ == "__main__":
    send_gptp()
