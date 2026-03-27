#!/bin/bash

echo "Starting Automotive Ethernet Dataset Generator..."

# Step 1: Launch Mininet with topology
sudo mn --custom topology/auto_eth_topology.py --topo autoeth --controller=default --mac --switch ovsk --link tc &

sleep 5

# Step 2: Start normal traffic
python3 traffic/normal_avtp.py &
python3 traffic/normal_gptp.py &
python3 traffic/normal_udp.py &

# Step 3: Start attack traffic (example: SYN flood)
python3 attacks/syn_flood.py &

# Step 4: Capture traffic
./capture/capture_switch.sh

# Step 5: Process PCAP into CSV
python3 processing/pcap_to_csv.py

# Step 6: Apply PCA
python3 processing/apply_pca.py

# Step 7: Apply Time Windowing
python3 processing/time_windowing.py

echo "Dataset generation complete!"
