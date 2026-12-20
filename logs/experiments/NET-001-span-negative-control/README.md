# NET-001 — SPAN Negative Control

## Overview

This experiment forms part of the dissertation *Comparative Evaluation of Lightweight Detection Strategies for Layer-2 Denial-of-Service Attacks in Controlled Environments*.

The experiment establishes baseline network traffic visibility before configuring Switch Port Analyser (SPAN) functionality on the Cisco Catalyst 2960.

## Aim

To establish whether the Raspberry Pi sensor can observe known unicast traffic exchanged between two independent hosts on a switched Ethernet network without port mirroring enabled.

## Hypothesis

Without SPAN enabled, the Raspberry Pi sensor should not observe known unicast ICMP traffic exchanged between the Fedora laptop and the victim computer.

## Experimental Environment

| Device | IP Address | Switch Port | Purpose |
| Cisco Catalyst 2960 | 192.168.0.200 | N/A | Layer-2 switching |
| Victim PC (Linux Mint) | 192.168.0.201 | Fa0/1 | Traffic destination |
| Fedora laptop | 192.168.0.202 | Fa0/2 | Traffic generation |
| Raspberry Pi | None (eth0) | Fa0/10 | Passive packet capture |
| Raspberry Pi | DHCP (wlan0) | N/A | Remote administration |

The Ethernet interface of the Raspberry Pi was configured with IPv4 and IPv6 addressing disabled. Remote administration was performed independently using its wireless interface.

## Experimental Variables

| Variable | Description |
|---|---|
| Independent variable | SPAN configuration (disabled) |
| Dependent variable | Number of ICMP packets captured by the sensor |
| Controlled variables | Network topology, hardware, traffic source, traffic destination, packet count, capture interface and capture filter |

The independent variable is subsequently modified in NET-002, allowing comparison between the two experimental conditions.

## Experimental Controls

- SPAN disabled on the Cisco Catalyst 2960.
- Sensor connected to Fa0/10.
- Victim computer connected to Fa0/1.
- Traffic generator connected to Fa0/2.
- Packet capture restricted to the sensor Ethernet interface.
- ICMP capture filter applied.
- Ten ICMP echo requests generated.
- Management traffic separated from the capture interface.
- Physical network topology maintained consistently between control experiments.

## Procedure

### 1. Verify switch configuration

Using the Cisco serial console:

```text
enable
terminal length 0
show running-config
show monitor session all
```

Confirm that no SPAN session is active.

### 2. Verify sensor interface configuration

On the Raspberry Pi:

```bash
ip -br addr
ip route
nmcli device status
```

The Ethernet interface should be active without IPv4 or IPv6 addressing.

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

## Success Criteria

The experiment is considered successful if:

- All ten ICMP echo requests receive corresponding replies.
- The traffic generator reports zero packet loss.
- The Raspberry Pi sensor captures no ICMP packets associated with the test.
- No packets are reported as dropped by the capture kernel.

## Results

| Metric | Expected | Observed |
|---|---:|---:|
| ICMP echo requests transmitted | 10 | 10 |
| ICMP echo replies received | 10 | 10 |
| End-host packet loss | 0% | 0% |
| ICMP echo requests captured by sensor | 0 | 0 |
| ICMP echo replies captured by sensor | 0 | 0 |
| Total ICMP packets captured | 0 | 0 |
| Packets received by capture filter | 0 | 0 |
| Packets dropped by capture kernel | 0 | 0 |

### ICMP Round-Trip Time

| Metric | Observed |
|---|---:|
| Minimum RTT | 0.286 ms |
| Mean RTT | 0.409 ms |
| Maximum RTT | 0.715 ms |
| RTT mean deviation | 0.117 ms |
| Ping test duration | 9.229 seconds |

### Packet Capture Output

```text
0 packets captured
0 packets received by filter
0 packets dropped by kernel
```

### Result

**PASS — Expected negative control behaviour observed.**

All ten ICMP echo requests received corresponding replies, confirming successful communication between the Fedora laptop and victim computer.

No ICMP packets were observed by the Raspberry Pi sensor during the test.

## Interpretation

The results support the hypothesis that the Raspberry Pi sensor does not ordinarily observe known unicast traffic exchanged between other hosts on a switched Ethernet network.

Despite successful communication between the Fedora laptop and victim computer, the sensor captured no ICMP packets.

This behaviour is consistent with conventional Layer-2 switching, whereby known unicast Ethernet frames are forwarded towards their intended destination rather than replicated across all switch ports.

The experiment establishes a baseline against which the effect of enabling SPAN can be evaluated in NET-002.

## Evidence

| File | Description | Status |
|---|---|---|
| [ping.txt](ping.txt) | ICMP traffic generation, packet loss and round-trip time statistics | Available |
| [tcpdump.txt](tcpdump.txt) | Sensor packet capture output and statistics | Available |
| [switch-config.txt](switch-config.txt) | Cisco running configuration | Partial |

The traffic generation and packet capture results were verified using the retained terminal output.

The retained switch configuration record is incomplete and does not contain an explicit SPAN session status report.

## Limitations

- The experiment evaluates known unicast ICMP traffic visibility only.
- The absence of captured ICMP packets does not establish the absence of broadcast, multicast or unknown unicast traffic.
- The experiment was conducted using a low volume of network traffic.
- The retained switch configuration record is incomplete.
- No raw PCAP file was retained.
- The experiment validates the experimental data collection infrastructure rather than the effectiveness of intrusion detection strategies.

## Dissertation Relevance

This experiment provides supporting evidence for:

- Section 3.1.2 — Network Topology.
- Section 3.1.7 — Experimental Controls.
- Section 4.1.2 — Packet Capture.

The experiment establishes the baseline network visibility required to validate the subsequent SPAN configuration.

## Subsequent Experiment

[NET-002 — SPAN Positive Control](../NET-002-span-positive-control/)

The procedure will be repeated with SPAN enabled, mirroring both ingress and egress traffic associated with Fa0/1 to the sensor connected to Fa0/10.

The expected result is the successful capture of ten ICMP echo requests and ten corresponding echo replies.

## Experiment Metadata

| Parameter | Value |
|---|---|
| Experiment ID | NET-001 |
| Date | 19 December 2026 |
| Researcher | John Dopping-Hepenstal |
| Experiment type | Negative control |
| Status | Completed |
| Result | PASS |
| Subsequent experiment | NET-002 |
