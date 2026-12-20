# NET-002 — SPAN Positive Control

## Overview

This experiment forms part of the dissertation *Comparative Evaluation of Lightweight Detection Strategies for Layer-2 Denial-of-Service Attacks*.

This experiment follows NET-001 (SPAN Negative Control), repeating the same traffic generation and packet capture procedure with port mirroring enabled.

## Aim

To validate the Switch Port Analyser (SPAN) configuration on the Cisco Catalyst 2960 and establish that the Raspberry Pi sensor can observe bidirectional unicast traffic exchanged between the Fedora laptop and the victim computer.

## Hypothesis

With SPAN configured to mirror both ingress and egress traffic from the victim computer's switch port, the Raspberry Pi sensor should observe all ten ICMP echo requests and their corresponding echo replies.

## Experimental Environment

| Device | IP Address | Switch Port | Purpose |
|---|---|---|---|
| Cisco Catalyst 2960 | 192.168.0.200 | N/A | Layer 2 switching and port mirroring |
| Victim PC (Linux Mint) | 192.168.0.201 | Fa0/1 | Traffic destination |
| Fedora laptop | 192.168.0.202 | Fa0/2 | Traffic generation |
| Raspberry Pi | None (eth0) | Fa0/10 | Passive packet capture |
| Raspberry Pi | DHCP (wlan0) | N/A | Remote administration |

The Raspberry Pi Ethernet interface remains configured without IPv4 or IPv6 addressing. Remote administration is facilitated independently through its wireless interface.

## Experimental Variables

| Variable | Description |
|---|---|
| Independent variable | SPAN enabled or disabled |
| Dependent variable | Number of ICMP packets captured by the sensor |
| Controlled variables | Network topology, hardware, traffic source, traffic destination, packet count, capture interface and capture filter |

## Experimental Controls

- Identical physical network topology to NET-001.
- Sensor connected to Fa0/10.
- Packet capture restricted to eth0.
- ICMP capture filter applied.
- Ten ICMP echo requests generated.
- Management traffic separated from the capture interface.
- Only the victim computer's switch port mirrored to avoid duplicate observations caused by monitoring both communicating ports.

## Procedure

### 1. Configure SPAN

Using the Cisco serial console:

```text
enable
configure terminal
monitor session 1 source interface FastEthernet0/1 both
monitor session 1 destination interface FastEthernet0/10
end
```

### 2. Verify switch configuration

```text
terminal length 0
show monitor session 1
show running-config
```

Expected SPAN configuration:

| Parameter | Value |
|---|---|
| Session | 1 |
| Source interface | Fa0/1 |
| Traffic direction | Both (Rx and Tx) |
| Destination interface | Fa0/10 |

### 3. Verify sensor interface configuration

On the Raspberry Pi:

```bash
ip -br addr
ip route
nmcli device status
```

### 4. Initiate packet capture

On the Raspberry Pi:

```bash
sudo tcpdump -i eth0 -nn -e icmp
```

### 5. Generate unicast traffic

On the Fedora laptop:

```bash
ping -c 10 192.168.0.201
```

### 6. Terminate packet capture

Following completion of the ping sequence, terminate tcpdump using Ctrl+C and record the captured packets and capture statistics.

### 7. Save switch configuration

Following successful validation:

```text
copy running-config startup-config
```

## Results

| Metric | Expected | Observed |
|---|---:|---:|
| ICMP echo requests transmitted | 10 | TBC |
| ICMP echo replies received | 10 | TBC |
| Packet loss | 0% | TBC |
| ICMP echo requests captured | 10 | TBC |
| ICMP echo replies captured | 10 | TBC |
| Total ICMP packets captured | 20 | TBC |
| Packets dropped by capture kernel | 0 | TBC |
| Capture completeness | 100% | TBC |

### Comparison with NET-001

| Metric | NET-001 (SPAN disabled) | NET-002 (SPAN enabled) |
|---|---:|---:|
| Expected ICMP packets captured | 0 | 20 |
| Observed ICMP packets captured | TBC | TBC |

## Success Criteria

The experiment is considered successful if:

- All ten ICMP echo requests receive corresponding replies.
- The Raspberry Pi captures all twenty test ICMP packets.
- Captured packets contain the expected source and destination addresses.
- No test packets are duplicated.
- No packets are reported as dropped by the capture kernel.
- Wireless management connectivity remains operational.

## Evidence

| File | Description |
|---|---|
| `ping.txt` | ICMP traffic generation and packet loss statistics |
| `tcpdump.txt` | Captured ICMP packets and capture statistics |
| `switch-config.txt` | Cisco running configuration and SPAN session status |
| `sensor-config.txt` | Raspberry Pi interface and routing configuration |

## Interpretation

Successful observation of both ICMP echo requests and their corresponding replies would demonstrate that SPAN provides the Raspberry Pi sensor with visibility of bidirectional unicast traffic associated with the victim computer.

Comparison with NET-001 would demonstrate the effect of enabling port mirroring whilst maintaining consistent experimental conditions.

This would validate the suitability of the configured network topology for passive traffic collection and subsequent development and evaluation of the intrusion detection system.

## Limitations

- This experiment validates ICMP traffic visibility only.
- The experiment does not establish capture performance under high traffic loads.
- SPAN visibility is restricted to traffic associated with the configured source interface.
- SPAN destination port oversubscription may result in packet loss under higher traffic loads.
- Successful packet capture does not establish the accuracy or effectiveness of the proposed intrusion detection strategies.

## Dissertation Relevance

- Section 3.1.2 — Network Topology
- Section 3.1.7 — Experimental Controls
- Section 4.1.2 — Packet Capture

## Subsequent Experiment

**NET-003 — ARP Traffic Visibility Validation**

Validate the sensor's ability to capture and distinguish ARP requests and replies, establishing its suitability for subsequent ARP-based anomaly detection experiments.

## Experiment Metadata

- Date: TBC
- Experiment ID: NET-002
- Preceding experiment: NET-001
- Researcher: John Dopping
- Status: Awaiting experimental results
