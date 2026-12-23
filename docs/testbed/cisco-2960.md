# Cisco Catalyst 2960 — Network Switch

## Purpose

The Cisco Catalyst 2960 provides Layer-2 Ethernet switching within the experimental network and facilitates passive network monitoring through Switch Port Analyser (SPAN) functionality.

The switch allows the Raspberry Pi intrusion detection sensor to observe traffic associated with the victim computer without being positioned directly within the communication path.

## Hardware Specifications

| Component | Specification |
|---|---|
| Manufacturer | Cisco Systems |
| Product family | Catalyst 2960 |
| Model | WS-C2960-24TT-L |
| Hardware revision | E0 |
| Processor architecture | PowerPC 405 |
| Memory | 64 MB |
| Fast Ethernet ports | 24 × 10/100 Mbps |
| Gigabit Ethernet ports | 2 × 10/100/1000 Mbps |
| IOS version | 15.0(2)SE4 |
| Software image | C2960-LANBASEK9-M |

## Management Configuration

| Parameter | Configuration |
|---|---|
| Hostname | Dissertation-SW1 |
| Management interface | VLAN 1 |
| IPv4 address | 192.168.0.200 |
| Subnet mask | 255.255.255.0 |
| Default gateway | 192.168.0.1 |
| Primary DNS | 192.168.0.1 |
| Secondary DNS | 1.1.1.1 |
| System routing MTU | 1500 bytes |
| Spanning tree mode | PVST |
| Serial console speed | 9600 baud |

### Serial Console Access

Out-of-band switch management is performed from the Fedora laptop using a USB-to-RJ45 serial console cable and Minicom.

```bash
sudo minicom -D /dev/ttyUSB0 -b 9600
```

Serial console access is independent of experimental Ethernet connectivity, allowing the switch to remain manageable during network disruption.

### Management Interface Configuration

```text
enable
configure terminal
hostname Dissertation-SW1

interface Vlan1
 ip address 192.168.0.200 255.255.255.0
 no shutdown
 exit

ip default-gateway 192.168.0.1
ip name-server 192.168.0.1
ip name-server 1.1.1.1

end
copy running-config startup-config
```

## Physical Port Allocation

| Interface | Connected Device | Negotiated Speed | Duplex |
|---|---|---|---|
| Fa0/1 | Victim PC | 100 Mbps | Full |
| Fa0/2 | Fedora traffic generator | 100 Mbps | Full |
| Fa0/10 | Raspberry Pi IDS sensor | 100 Mbps | Full |
| Gi0/1 | Upstream consumer switch | 1000 Mbps | Full |

The negotiated link speeds were observed during inspection of the switch configuration before enabling SPAN on 20 December 2026.

## SPAN Configuration

Local SPAN session 1 is used to replicate ingress and egress traffic associated with the victim computer.

| Parameter | Configuration |
|---|---|
| Session | 1 |
| Source interface | FastEthernet0/1 |
| Direction | Both (Rx and Tx) |
| Destination interface | FastEthernet0/10 |

### Enable SPAN

```text
enable
configure terminal
monitor session 1 source interface FastEthernet0/1 both
monitor session 1 destination interface FastEthernet0/10
end
```

### Disable SPAN

Used when conducting negative control experiments.

```text
configure terminal
no monitor session 1
end
```

### Verify Configuration

```text
terminal length 0
show monitor session all
show interfaces status
show running-config
show version
```

Following verification, the intended configuration can be saved:

```text
copy running-config startup-config
```

## Design Justification

Mirroring the victim computer's switch port in both directions provides the sensor with visibility of traffic entering and leaving the monitored host.

Monitoring a single source port avoids unnecessary duplication of traffic that could occur if both communicating hosts were configured as SPAN sources.

The Raspberry Pi is connected to a dedicated SPAN destination port and does not require Ethernet IP addressing to receive mirrored frames.

## Experimental Validation

Two control experiments were conducted to establish the effect of SPAN on network traffic visibility.

| Experiment | Configuration | Evidence |
|---|---|---|
| NET-001 | SPAN disabled | Negative control |
| NET-002 | SPAN enabled | 10 ICMP requests and 10 replies captured |

NET-002 recorded twenty ICMP packets with no packets dropped by the capture kernel.

The complete configuration evidence for NET-002 remains to be collected.

## Experimental Limitations

- The monitored Ethernet interfaces are limited to 100 Mbps.
- Mirrored bidirectional traffic may exceed the capacity of the SPAN destination interface.
- SPAN visibility is restricted to the configured source interface.
- Zero kernel capture drops do not independently establish zero packet loss within the switch.
- SPAN configuration must be verified following each power cycle.
- The switch clock was observed to report an incorrect date; experimental timestamps should therefore be obtained from synchronised Linux hosts.

## Network Isolation

The development testbed currently includes an uplink to the existing local network.

Before disruptive traffic experiments are performed, the experimental environment must be isolated from unrelated devices and networks.

Isolation status must be verified and recorded as part of the experimental controls.

## Supporting Evidence

- [NET-001 — SPAN Negative Control](../../logs/experiments/NET-001-span-negative-control/)
- [NET-002 — SPAN Positive Control](../../logs/experiments/NET-002-span-positive-control/)

Hardware identification and configuration records should also be maintained in `logs/system/cisco-2960/`.
