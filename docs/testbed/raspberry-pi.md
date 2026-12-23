# Raspberry Pi — IDS Sensor

## Purpose

The Raspberry Pi acts as a dedicated passive intrusion detection sensor, receiving mirrored Ethernet traffic from a Cisco Catalyst 2960 switch.

The device provides a resource-constrained computing platform for evaluating the effectiveness and computational efficiency of lightweight intrusion detection strategies.

## Hardware Specifications

| Component | Specification |
|---|---|
| Enclosure | Elecrow CrowPi |
| Model | Raspberry Pi 4 Model B |
| Hardware revision | 1.5 |
| Processor | Broadcom BCM2711 |
| CPU architecture | ARM Cortex-A72, quad-core |
| RAM | To be confirmed |
| Storage | 32 GB microSD |
| Network interface | Gigabit Ethernet |
| Wireless interface | Integrated Wi-Fi |
| Experimental Ethernet link speed | 100 Mbps |

## Software Specifications

| Component | Specification |
|---|---|
| Operating system | Raspberry Pi OS Desktop |
| Architecture | 64-bit |
| Kernel version | To be confirmed |
| Python version | To be confirmed |
| Hostname | ids-sensor |
| Network management | NetworkManager |

## Network Configuration

The Raspberry Pi uses two independent network interfaces to separate passive packet capture from remote administration.

| Parameter | Ethernet | Wireless |
|---|---|---|
| Interface | eth0 | wlan0 |
| Purpose | Passive packet capture | Remote administration |
| IPv4 configuration | Disabled | DHCP |
| IPv6 configuration | Disabled | Automatically configured |
| Switch port | FastEthernet0/10 | N/A |
| Default gateway | None | Supplied by DHCP |

### Ethernet Capture Interface

The Ethernet interface is configured without IPv4 or IPv6 addressing and connected directly to the SPAN destination port of the Cisco Catalyst 2960.

This configuration allows Ethernet frames to be captured without requiring the sensor to participate directly in experimental IP communication.

The existing NetworkManager connection profile is `netplan-eth0`.

The previous addressing, DNS and routing configuration was removed using the following command:

```bash
sudo nmcli connection modify "netplan-eth0" \
  ipv4.addresses "" \
  ipv4.gateway "" \
  ipv4.dns "" \
  ipv4.dns-search "" \
  ipv4.routes "" \
  ipv4.method disabled \
  ipv6.addresses "" \
  ipv6.gateway "" \
  ipv6.dns "" \
  ipv6.dns-search "" \
  ipv6.routes "" \
  ipv6.method disabled \
  connection.autoconnect yes
```

Activate the Ethernet connection:

```bash
sudo nmcli connection up "netplan-eth0"
```

### Wireless Management Interface

The wireless interface provides independent SSH connectivity for sensor administration.

DHCP addressing was retained following successful wireless configuration through the Raspberry Pi graphical desktop.

A static wireless management address was not necessary for the experimental design and introduced avoidable configuration difficulties.

Remote administration can be performed using the sensor hostname:

```bash
ssh john@ids-sensor.local
```

Wireless connectivity was successfully validated with the Ethernet cable physically disconnected.

## Configuration Verification

```bash
ip -br addr
ip route
nmcli device status
nmcli connection show --active
```

Verify that Ethernet addressing is disabled:

```bash
nmcli -f ipv4.method,ipv6.method connection show "netplan-eth0"
```

The intended configuration is an active Ethernet interface without IPv4 or IPv6 addresses, alongside an operational wireless management connection.

## Software Tools

| Tool | Purpose |
|---|---|
| Python | IDS execution |
| Scapy | Packet feature extraction and PCAP ingestion |
| tcpdump | Independent packet capture and validation |
| NetworkManager | Network interface configuration |
| OpenSSH | Remote administration |
| Git | Software deployment and version control |

Installed versions should be recorded before formal experimental evaluation.

## IDS Deployment

```bash
git clone https://github.com/Doppinator/network-anomaly-detector.git
cd network-anomaly-detector

python3 -m venv .venv
source .venv/bin/activate

python -m pip install -r requirements.txt
```

Offline traffic analysis:

```bash
python -m ids.runner capture.pcap --duration 60
```

## Packet Capture

### Human-readable packet capture

```bash
sudo tcpdump -i eth0 -nn -e
```

### Raw PCAP capture

```bash
sudo tcpdump -i eth0 -nn -s 0 -w capture.pcap
```

### Offline inspection

```bash
tcpdump -nn -e -r capture.pcap
```

Packet capture statistics should be retained alongside experimental PCAP files to support the identification of capture errors and potential packet loss.

## Packet Capture Validation

### Initial Capture Validation — 16 December 2026

**Objective:** Verify packet capture functionality following installation of the operating system and network analysis tools.

**Method:** Capture ten packets from the wireless interface using tcpdump.

**Success criterion:** Ten packets captured successfully without capture or permission errors.

**Supporting evidence:** [Initial capture validation](../../logs/system/raspberry-pi/2026-12-16_capture_validation.txt).

**Limitation:** This test validates basic capture functionality only.

### Independent Wireless Management Validation

The Ethernet cable was physically disconnected and connectivity was verified through the wireless interface.

This demonstrated that sensor administration could operate independently of the experimental capture connection.

### SPAN Validation

| Experiment | Description |
|---|---|
| NET-001 | Negative control with SPAN disabled |
| NET-002 | Positive control with SPAN enabled |

NET-002 recorded ten ICMP echo requests and ten corresponding replies, with twenty packets captured and no packets dropped by the capture kernel.

This demonstrates successful bidirectional ICMP traffic visibility under the tested conditions.

## Computational Performance Measurement

The Raspberry Pi will provide the platform for evaluating the computational requirements of the proposed detection strategies.

The following conditions should be recorded and controlled:

- Idle CPU utilisation.
- Baseline memory utilisation.
- CPU utilisation during traffic processing.
- Memory utilisation during traffic processing.
- CPU temperature.
- Operating system and kernel versions.
- Python and Scapy versions.
- Background processes and services.
- Wireless management activity during performance measurements.

The operating system and background service configuration should remain consistent across comparable experimental runs.

## Experimental Limitations

- The SPAN destination interface operates at 100 Mbps despite the Raspberry Pi supporting Gigabit Ethernet.
- Wireless management and background desktop processes may contribute to computational resource usage.
- DHCP may result in changes to the wireless management address.
- Successful capture of low-rate ICMP traffic does not establish capture completeness under high traffic loads.
- Wireless management must not provide an unintended connection between isolated experimental traffic and unrelated networks.

## Supporting Evidence

- [Raspberry Pi system records](../../logs/system/raspberry-pi/)
- [NET-001 — SPAN Negative Control](../../logs/experiments/NET-001-span-negative-control/)
- [NET-002 — SPAN Positive Control](../../logs/experiments/NET-002-span-positive-control/)
