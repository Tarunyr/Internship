from scapy.all import rdpcap
import pandas as pd

def pcap_to_csv(pcap_file, csv_file):
    packets = rdpcap(pcap_file)
    data = []

    for pkt in packets:
        row = {
            "time": pkt.time,
            "src": pkt[0][1].src if pkt.haslayer("IP") else None,
            "dst": pkt[0][1].dst if pkt.haslayer("IP") else None,
            "proto": pkt[0][1].proto if pkt.haslayer("IP") else None,
            "length": len(pkt)
        }
        data.append(row)

    df = pd.DataFrame(data)
    df.to_csv(csv_file, index=False)
    print(f"Saved {csv_file}")

if __name__ == "__main__":
    pcap_to_csv("../capture/capture.pcap", "../processing/capture.csv")
