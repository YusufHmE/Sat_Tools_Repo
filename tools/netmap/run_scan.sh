#!/bin/bash

TS=$(date +"%Y-%m-%d_%H-%M-%S")
OUTDIR="artifacts/netmap/$TS"
mkdir -p "$OUTDIR"

# CHANGE THIS to your subnet (examples below)
SUBNET="192.168.xxx.xxx/24"

nmap -sS -p 1-1024 -oX "$OUTDIR/nmap.xml" "$SUBNET"

echo "Scan complete: $OUTDIR/nmap.xml"

