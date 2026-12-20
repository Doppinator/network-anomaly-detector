# NET-002 — SPAN Positive Control

## Overview

This experiment forms part of the dissertation *Comparative Evaluation of Lightweight Detection Strategies for Layer-2 Denial-of-Service Attacks in Controlled Environments*.

The experiment follows NET-001 (SPAN Negative Control), repeating the same traffic generation and packet capture procedure with port mirroring enabled.

## Aim

To validate the Switch Port Analyser (SPAN) configuration on the Cisco Catalyst 2960 and establish that the Raspberry Pi sensor can observe bidirectional unicast traffic exchanged between the Fedora laptop and the victim computer.

## Hypothesis

With SPAN configured to mirror both ingress and egress traffic associated with the victim computer's switch port, the Raspberry Pi sensor should observe all ten ICMP echo requests and their corresponding echo replies.

## Experimental Environment

| Device | IP Address | Switch Port | Purpose |
|---|---|---|---|
| Cisco Catalyst 2960 | 192.168.0.200 | N/A | Layer-2 switching and port mirroring |
| Victim PC (Linux Mint) | 192.168.0.201 | Fa0/1 | Traffic destination |
| Fedora laptop | 192.168.0.202 | Fa0/2 | Traffic generation |
| Raspberry Pi | None (eth0) | Fa0/10 | Passive packet capture |
| Raspberry Pi | DHCP (wlan0) | N/A | Remote administration |

The Ethernet interface of the Raspberry Pi remains configured with IPv4 and IPv6 addressing disabled. Remote administration is performed independently using its wireless interface.

## Experimental Variables

| Variable | Description |
|---|---|
| Independent variable | SPAN configuration (enabled) |
| Dependent variable | Number of ICMP packets captured by the sensor |
| Controlled variables | Network topology, hardware, traffic source, traffic destination, packet count, capture interface and capture filter |

The SPAN configuration represents the intended change in experimental conditions compared with NET-001.

## Experimental Controls

- Physical network topology maintained consistently with NET-001.
- Sensor connected to Fa0/10.
- Victim computer connected to Fa0/1.
- Traffic generator connected to Fa0/2.
- Packet capture restricted to the sensor Ethernet interface.
- ICMP capture filter applied.
- Ten ICMP echo requests generated.
- Management traffic separated from the capture interface.
- Only the victim computer's switch port mirrored to avoid unnecessary duplication caused by monitoring both communicating ports.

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

Intended SPAN configuration:

| Parameter | Value |
|---|---|
| Session | 1 |
| SPAN type | Local |
| Source interface | FastEthernet0/1 |
| Traffic direction | Both (Rx and Tx) |
| Destination interface | FastEthernet0/10 |

### 3. Verify sensor interface configuration

On the Raspberry Pi:

```bash
ip -br addr
ip route
nmcli device status
```

The Ethernet interface should be active without IPv4 or IPv6 addressing.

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

Following successful validation, the intended switch configuration should be saved:

```text
copy running-config startup-config
```

Configuration persistence should be verified following subsequent power cycles.

## Success Criteria

The primary packet visibility objective is considered successful if:

- Ten ICMP echo requests are captured by the sensor.
- Ten corresponding ICMP echo replies are captured.
- All twenty expected test packets are observed.
- Captured packets contain the expected source and destination addresses.
- ICMP sequence numbers correspond between requests and replies.
- No duplicate test packets are observed.
- No packets are reported as dropped by the capture kernel.

Additional verification should establish that:

- All ten echo replies were received by the traffic generator.
- End-host packet loss was zero.
- The intended SPAN session was active.
- Wireless management connectivity remained operational.

## Results

| Metric | Expected | Observed |
|---|---:|---:|
| ICMP echo requests transmitted | 10 | 10 observed at sensor |
| ICMP echo replies received by Fedora | 10 | Not independently verified |
| End-host packet loss | 0% | Not independently verified |
| ICMP echo requests captured | 10 | 10 |
| ICMP echo replies captured | 10 | 10 |
| Total ICMP packets captured | 20 | 20 |
| Packets received by capture filter | 20 | 20 |
| Packets dropped by capture kernel | 0 | 0 |
| Duplicate test packets observed | 0 | 0 |
| Expected test packets observed | 100% | 100% |

### Packet Sequence Verification

The captured ICMP packets contained a consistent ICMP identifier of 33871, with sequence numbers ranging from 1 to 10.

Each captured ICMP echo request had a corresponding echo reply with the same identifier and sequence number.

| Parameter | Observed |
|---|---|
| Request source | 192.168.0.202 |
| Request destination | 192.168.0.201 |
| Reply source | 192.168.0.201 |
| Reply destination | 192.168.0.202 |
| ICMP identifier | 33871 |
| ICMP sequence numbers | 1–10 |
| Reported Ethernet frame length | 98 bytes |
| First packet timestamp | 00:04:39.726806 |
| Last packet timestamp | 00:04:48.938279 |
| Observed traffic duration | 9.211 seconds |

### Packet Capture Output

```text
20 packets captured
20 packets received by filter
0 packets dropped by kernel
```

### Comparison with NET-001

| Metric | NET-001 (SPAN disabled) | NET-002 (SPAN enabled) |
|---|---:|---:|
| Expected ICMP packets captured | 0 | 20 |
| Observed ICMP requests | 0 | 10 |
| Observed ICMP replies | 0 | 10 |
| Total ICMP packets captured | 0 | 20 |
| Packets dropped by capture kernel | 0 | 0 |

### Result

**PASS — Primary packet visibility objective achieved.**

All twenty expected test packets were observed by the Raspberry Pi sensor, consisting of ten ICMP echo requests and ten corresponding echo replies.

All expected ICMP sequence numbers were present and no duplicate test packets were observed.

Supplementary configuration and traffic generation evidence remains incomplete, preventing independent verification of all secondary success criteria.

## Interpretation

The results demonstrate that the Raspberry Pi sensor successfully observed bidirectional ICMP traffic exchanged between the Fedora laptop and victim computer following the reported configuration of SPAN.

Comparison with NET-001 demonstrates a measurable difference in packet visibility between the two experimental conditions. Without SPAN, no ICMP packets were observed. Following the configuration of SPAN, all twenty expected ICMP packets were captured.

The observation of all expected sequence numbers and corresponding echo replies supports the completeness of packet capture under the tested conditions.

The results support the suitability of SPAN as a mechanism for passive network monitoring within the experimental testbed.

Monitoring the victim computer's switch port provides visibility of traffic entering and leaving the monitored host without requiring the sensor to participate directly in IP communication.

This provides a foundation for subsequent ARP traffic visibility validation and development of the intrusion detection system.

## Evidence

| File | Description | Status |
|---|---|---|
| [tcpdump.txt](tcpdump.txt) | Captured ICMP packets and capture statistics | Available |
| ping.txt | Traffic generation and end-host packet loss statistics | Not retained |
| [switch-config.txt](switch-config.txt) | Cisco running configuration and SPAN session status | Awaiting completion |
| [sensor-config.txt](sensor-config.txt) | Raspberry Pi interface and routing configuration | Awaiting completion |
| Raw PCAP | Original captured Ethernet frames | Not retained |

The original human-readable tcpdump output provides evidence of successful observation of the expected bidirectional ICMP traffic.

However, the absence of the original traffic generator output prevents independent verification of end-host packet loss and round-trip time.

The empty switch and sensor configuration records must not be treated as completed experimental evidence.

## Repeat Experiment

A repeat experiment is required to collect the missing supplementary evidence and verify reproducibility.

The repeat should retain:

- Fedora ping output.
- Human-readable tcpdump output.
- Raw PCAP file.
- Cisco running configuration.
- SPAN session status.
- Raspberry Pi interface and routing configuration.
- Experiment date and time.

Evidence collected during subsequent runs should be stored separately from the original capture to preserve its provenance.

The original packet capture must not be overwritten or presented as having originated from a subsequent experimental run.

## Limitations

- The experiment validates low-rate ICMP traffic visibility only.
- The experiment does not establish capture performance under high traffic loads.
- SPAN visibility is restricted to traffic associated with the configured source interface.
- The 100 Mbps SPAN destination interface may become oversubscribed when mirroring bidirectional traffic.
- Zero packets dropped by the capture kernel does not independently establish the absence of packet loss within the switch.
- The original Fedora ping output was not retained.
- Switch and sensor configuration records remain incomplete.
- No raw PCAP file was retained.
- Configuration persistence following a power cycle was not established by the original experiment.
- Successful packet capture does not establish the accuracy or effectiveness of the proposed intrusion detection strategies.

## Dissertation Relevance

This experiment provides supporting evidence for:

- Section 3.1.1 — Experimental Environment and Equipment.
- Section 3.1.2 — Network Topology.
- Section 3.1.7 — Experimental Controls.
- Section 4.1.2 — Packet Capture.

Together with NET-001, the experiment supports the validation of the data collection infrastructure required for subsequent intrusion detection experiments.

## Subsequent Experiment

**NET-003 — ARP Traffic Visibility Validation**

Validate the sensor's ability to capture legitimate ARP requests and corresponding replies.

The subsequent experiment will retain a raw PCAP file for offline processing using the Python intrusion detection artefact.

This will support verification of Ethernet and ARP feature extraction and traffic window aggregation.

## Experiment Metadata

| Parameter | Value |
|---|---|
| Experiment ID | NET-002 |
| Date | 20 December 2026 (provisional) |
| Researcher | John Dopping-Hepenstal |
| Experiment type | Positive control |
| Preceding experiment | NET-001 |
| Status | Primary objective achieved; supplementary evidence incomplete |
| Result | PASS (packet visibility) |
| Subsequent experiment | NET-003 |
