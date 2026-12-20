# NET-001 — SPAN Negative Control

## Overview

This experiment forms part of the dissertation *Comparative Evaluation of Lightweight Detection Strategies for Layer-2 Denial-of-Service Attacks*.

## Aim

To establish a baseline for unicast traffic visibility on a switched Ethernet network prior to configuring Switch Port Analyser (SPAN) functionality on the Cisco Catalyst 2960.

## Hypothesis

Without port mirroring enabled, the Raspberry Pi sensor should not observe known unicast ICMP traffic exchanged between the Fedora laptop and the victim computer.

## Experimental Environment

| Device | IP Address | Switch Port | Purpose |
|---|---|---|---|
| Cisco Catalyst 2960 | 192.168.0.200 | N/A | Layer 2 switching |
| Victim PC (Linux Mint) | 192.168.0.201 | Fa0/1 | Traffic destination |
| Fedora laptop | 192.168.0.202 | Fa0/2 | Traffic generation |
| Raspberry Pi | None (eth0) | Fa0/10 | Passive packet capture |
| Raspberry Pi | DHCP (wlan0) | N/A | Remote administration |

The Raspberry Pi Ethernet interface was configured with IPv4 and IPv6 addressing disabled. Remote administration was performed independently using its wireless interface.

## Experimental Controls

- SPAN disabled on the Cisco Catalyst 2960.
- Sensor connected to Fa0/10.
- Packet capture restricted to the Ethernet interface.
- ICMP capture filter applied.
- Ten ICMP echo requests generated.
- Management traffic separated from the capture interface.

## Procedure

### 1. Verify switch configuration

Using the Cisco serial console:

```text
enable
terminal length 0
show running-config
show monitor session all
```

### 2. Verify sensor interface configuration

On the Raspberry Pi:

```bash
ip -br addr
ip route
nmcli device status
```

### 3. Initiate packet capture

On the Raspberry Pi:

```bash
sudo tcpdump -i eth0 -nn -e icmp
```

### 4. Generate unicast traffic

On the Fedora laptop:

```bash
ping -c 10 192.168.0.201
```

### 5. Terminate packet capture

Following completion of the ping sequence, terminate tcpdump using Ctrl+C and record the capture statistics.

## Results

| Metric | Expected | Observed |
|---|---:|---:|
| ICMP echo requests transmitted | 10 | TBC |
| ICMP echo replies received | 10 | TBC |
| Packet loss | 0% | TBC |
| ICMP packets captured by sensor | 0 | TBC |
| Packets dropped by capture kernel | 0 | TBC |

## Evidence

| File | Description |
|---|---|
| `ping.txt` | ICMP traffic generation and packet loss statistics |
| `tcpdump.txt` | Sensor packet capture output and statistics |
| `switch-config.txt` | Cisco running configuration and SPAN session status |
| `sensor-config.txt` | Raspberry Pi interface and routing configuration |

## Interpretation

The absence of captured ICMP traffic alongside successful communication between the Fedora laptop and victim computer would be consistent with conventional Layer 2 switching behaviour. Known unicast frames are forwarded towards their intended destination rather than replicated across all switch ports.

This experiment establishes a baseline against which the subsequent SPAN configuration can be validated.

## Limitations

This experiment evaluates known unicast ICMP traffic visibility only. It does not establish the absence of broadcast, multicast or unknown unicast traffic at the sensor interface.

The experiment validates the experimental data collection infrastructure rather than the accuracy or performance of the intrusion detection strategies.

## Dissertation Relevance

- Section 3.1.2 — Network Topology
- Section 3.1.7 — Experimental Controls

## Subsequent Experiment

**NET-002 — SPAN Positive Control**

Repeat the experiment with SPAN enabled, mirroring both ingress and egress traffic from Fa0/1 to Fa0/10.

The expected result is the successful capture of ten ICMP echo requests and ten corresponding echo replies.

## Experiment Metadata

- Date: 19 December 2026
- Experiment ID: NET-001
- Researcher: John Dopping
- Status: Conducted — results verification pending
