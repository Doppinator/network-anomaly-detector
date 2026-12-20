# Development Log

## 17 August 2026 — Initial Scapy Capture

### Objective

Test whether Python and Scapy can capture live network packets.

### Environment

- Pop!_OS
- Python 3.12
- Scapy
- VSCodium

### Result

Successfully captured five live packets.

### Observation

Initial captures were Ethernet/IP/UDP traffic containing mDNS rather than raw IEEE 802.11 frames.

### Next step

Investigate monitor mode and raw 802.11 packet capture.

---

## 18 August 2026 — Initial Packet Inspection

### Objective

Inspect the structure and contents of individual captured packets.

### Implementation

Scapy's packet inspection functionality was used to display the complete contents of captured packets.

### Result

An ARP packet was successfully captured and inspected, showing Ethernet and ARP layers together with fields including:

- Source MAC address
- Source IP address
- Destination MAC address
- Destination IP address
- ARP operation

### Observation

A single captured packet can contain multiple protocol layers. This demonstrated the distinction between the underlying packet structure and the information displayed by Scapy.

### Next step

Begin extracting individual fields from identified protocol layers.

---

## 18 August 2026 — Packet Processing with `prn`

### Environment CHange

- Pop!_OS
- Python 3.12
- Scapy
- VSCode

### Objective

Process each captured packet automatically rather than only displaying complete packet contents.

### Implementation

A `packet_received()` function was introduced and passed to Scapy's `sniff()` function using the `prn` parameter.

```python
sniff(count=5, prn=packet_received)

## 8 December 2026 — Traffic Window Aggregation

### Objective

Implement a mechanism for aggregating individual packet features into defined observation windows to enable statistical analysis of network traffic.

### Implementation

A `WindowFeatures` dataclass was introduced to store aggregated traffic statistics within one-second, non-overlapping observation windows. These statistics include total packet counts, ARP requests and replies, broadcast packet counts and unique source MAC addresses.

Packet timestamps are used to determine the appropriate observation window. Python sets are used to identify unique source MAC addresses without counting duplicate observations.

### Design Justification

Window aggregation separates packet inspection from detection logic, allowing multiple detection strategies to evaluate the same traffic statistics. Empty observation windows are retained to ensure that periods of inactivity are represented in the dataset.

### Next Step

Implement offline PCAP ingestion and connect the feature extraction and window aggregation modules to form a complete traffic processing pipeline.

## 16 December 2026 — Traffic Window Aggregation and Functional Verification

### Objective

Develop a mechanism for aggregating individual packet characteristics into measurable observations of network activity over fixed time intervals.

### Implementation

The `windows.py` module was implemented, introducing a `WindowFeatures` dataclass and an aggregation function that assigns packets to one-second, non-overlapping observation windows.

The following traffic characteristics are recorded:

- Total packet count.
- ARP packet count.
- ARP request and reply counts.
- Broadcast packet count.
- Number of unique source MAC addresses.

Empty observation windows are retained to represent periods of network inactivity.

### Testing and Results

Three automated unit tests were executed using Python's unittest framework.

| Test | Result |
|---|---|
| ARP feature extraction | Pass |
| Non-Ethernet packet handling | Pass |
| Traffic window aggregation | Pass |

All three tests passed, with a total reported execution time of 0.001 seconds.

### Observations

The results demonstrate that the implemented feature extraction and window aggregation mechanisms function as intended under the tested conditions. Detection effectiveness and computational efficiency have not yet been evaluated.

### Next Step

Complete offline PCAP ingestion and integrate the existing modules into a complete traffic processing pipeline.

### 17 December 2026 — Laboratory Network Configuration

**Objective:** Establish the physical network environment required for experimental evaluation of the IDS.

**Progress:**
- Obtained a replacement Cisco Catalyst 2960 following connectivity issues with the original switch.
- Obtained a USB-to-RJ45 serial console cable to facilitate out-of-band switch management.
- Connected the victim host to switch port 1, the Fedora laptop to port 2 and the Raspberry Pi to port 10.
- Established a provisional static IPv4 addressing scheme.
- Identified the Fedora USB Ethernet interface as `enp0s13f0u1u2`.

**Design decisions:**
- Use static IPv4 addressing to improve experimental consistency.
- Separate traffic generation from intrusion detection using independent physical devices.
- Use a dedicated switch port for mirrored traffic.
- Retain serial console access independently of experimental network availability.
- Maintain a dedicated NetworkManager connection profile for the experimental network.

**Issues encountered:**
- Previous NetworkManager profiles required removal following a change in Ethernet interface identification.
- Bash-specific command syntax was incompatible with the Fish shell environment.

**Outstanding tasks:**
- Complete static IPv4 configuration.
- Verify switch console access.
- Inspect existing Cisco IOS configuration.
- Configure SPAN.
- Verify host connectivity and packet capture.
- Validate network isolation before conducting experiments.

### 17 December 2026 — Laboratory Network Connectivity Validation

Successful deployment and initial configuration of the Cisco Catalyst WS-C2960-24TT-L running Cisco IOS 15.0(2)SE4.

A static management IPv4 address of 192.168.0.200/24 was assigned to the VLAN 1 switched virtual interface. Out-of-band serial console access and in-band IP management connectivity were successfully established.

ICMP connectivity tests confirmed communication between the Fedora laptop, Raspberry Pi, Cisco switch and home network gateway. Internet connectivity was also verified from the Raspberry Pi.

An initial discrepancy in physical port assignments was identified through inspection of the switch's MAC address table and subsequently corrected.

The laboratory network is operational in development mode. Victim host preparation, SPAN configuration and experimental isolation validation remain outstanding.