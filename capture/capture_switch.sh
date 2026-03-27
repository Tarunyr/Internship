#!/bin/bash

# Create capture directory if not exists
mkdir -p ../capture

# Capture traffic from the switch interface
tcpdump -i s1-eth1 -w ../capture/capture.pcap &
TCPDUMP_PID=$!

echo "Capturing traffic... Press Enter to stop."
read

# Stop tcpdump
kill $TCPDUMP_PID
echo "Capture saved to ../capture/capture.pcap"
