# Fedora Laptop — Traffic Generator and Development Workstation

## Purpose

The Fedora laptop acts as the traffic generation platform, primary software development workstation and administrative interface for the experimental network.

Separating traffic generation from intrusion detection allows experimental traffic to be generated independently of the Raspberry Pi sensor, reducing interference with measurements of sensor performance.

## Hardware Specifications

| Component | Specification |
|---|---|
| Manufacturer | Dell |
| Model | XPS 15 9520 |
| Processor | Intel Core i7-12700H |
| Architecture | x86-64 |
| Memory | To be confirmed |
| Ethernet connectivity | External Ethernet adapter |
| Experimental link speed | 100 Mbps, full duplex |

## Software Specifications

| Component | Specification |
|---|---|
| Operating system | Fedora Linux 44 |
| Desktop environment | KDE Plasma |
| Default shell | Fish |
| Hostname | DOPPXPS |
| Kernel version | To be confirmed |
| Python version | To be confirmed |

## Network Configuration

| Parameter | Configuration |
|---|---|
| Ethernet interface | enp0s13f0u1u2 |
| IPv4 address | 192.168.0.202 |
| Subnet mask | 255.255.255.0 |
| Switch interface | FastEthernet0/2 |
| Address assignment | Static IPv4 |
| Connection management | NetworkManager |

The Fedora laptop connects directly to the Cisco Catalyst 2960 through an external Ethernet adapter.

The configured interface provides a consistent source for experimental network traffic.

## Software Tools

| Tool | Purpose |
|---|---|
| Python | IDS development and experimental scripting |
| Scapy | Packet inspection and controlled traffic generation |
| Git | Version control |
| Minicom | Serial console administration of the Cisco switch |
| OpenSSH | Remote administration of the Raspberry Pi |
| ping | ICMP connectivity and traffic visibility validation |
| arping | Legitimate ARP traffic generation and validation |
| tcpdump | Independent packet inspection |
| ethtool | Ethernet interface and link verification |

Tool availability and installed versions should be verified before formal experimentation.

## Network Verification

The following commands establish the current interface configuration.

```fish
ip -br addr
ip route
nmcli device status
nmcli connection show --active
```

Inspect the Ethernet link:

```fish
sudo ethtool enp0s13f0u1u2
```

Verify connectivity to the victim computer:

```fish
ping -c 10 192.168.0.201
```

## Raspberry Pi Administration

The Raspberry Pi is administered through its independent wireless management interface.

```fish
ssh john@ids-sensor.local
```

Experimental evidence and PCAP files can be transferred using SCP.

```fish
scp john@ids-sensor.local:~/capture.pcap .
```

## Cisco Switch Administration

```fish
sudo minicom -D /dev/ttyUSB0 -b 9600
```

Serial management provides access to the switch configuration independently of its Ethernet management interface.

## IDS Development Environment

The dissertation artefact is maintained using Git and Python virtual environments.

```fish
git clone https://github.com/Doppinator/network-anomaly-detector.git
cd network-anomaly-detector

python3 -m venv .venv
source .venv/bin/activate.fish

python -m pip install -r requirements.txt
```

### Automated Testing

```fish
python -m unittest discover -s tests -v
```

### Offline Traffic Analysis

```fish
python -m ids.runner capture.pcap --duration 60
```

## Experimental Responsibilities

The Fedora laptop is responsible for:

- Generating controlled network traffic.
- Recording traffic generation parameters and timestamps.
- Administering the network switch.
- Remotely administering the Raspberry Pi.
- Developing and testing the IDS software.
- Collecting and organising experimental evidence.

## Experimental Controls

The following conditions should remain consistent across comparable experimental runs:

- Ethernet interface selection.
- Source IPv4 address.
- Traffic generation software and versions.
- Traffic generation parameters.
- Connection to the designated switch port.
- Background network activity.
- Physical network topology.

Disruptive traffic generation must be restricted to an authorised, isolated experimental environment.

## Supporting Evidence

- [NET-001 — SPAN Negative Control](../../logs/experiments/NET-001-span-negative-control/)
- [NET-002 — SPAN Positive Control](../../logs/experiments/NET-002-span-positive-control/)

System configuration records should be maintained in `logs/system/fedora-laptop/`.
