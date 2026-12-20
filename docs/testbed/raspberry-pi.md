# Raspberry Pi — IDS Sensor

## Purpose

The Raspberry Pi acts as a dedicated passive intrusion detection sensor, receiving mirrored Ethernet traffic from a Cisco Catalyst 2960 switch.

## Hardware specifications

| Component | Specification |
|---|---|
| Enclosure | Elecrow CrowPi |
| Model | Raspberry Pi 4 Model B |
| Hardware revision | 1.5 |
| Processor | Broadcom BCM2711 |
| CPU architecture | ARM Cortex-A72, quad-core |
| RAM | To be confirmed |
| Storage | 32GB microSD |
| Network interface | Gigabit Ethernet |
| Wireless interface | Integrated Wi-Fi |

## Software specifications

| Component | Specification |
|---|---|
| Operating system | Raspberry Pi OS Desktop |
| Architecture | 64-bit |
| Kernel version | To be confirmed |
| Python version | To be confirmed |
| Hostname | To be confirmed |

## Network configuration

Ethernet will be dedicated to passive packet capture through a Cisco SPAN destination port. Wi-Fi may be used for remote administration outside controlled experimental trials.

## Experimental considerations

- Record idle CPU and memory utilisation before experiments.
- Maintain consistent operating system and background service configurations.
- Disable unnecessary services during performance evaluation.
- Record significant configuration changes.

## Supporting evidence

Raw hardware and software configuration records are maintained in `logs/system/raspberry-pi/`.

## Packet Capture Validation

**Date:** 16 December 2026

**Objective:** Verify packet capture functionality on the Raspberry Pi following installation of the operating system and network analysis tools.

**Method:** Capture ten packets from the wireless network interface using tcpdump.

**Success criterion:** Ten packets captured successfully without capture or permission errors.

**Supporting evidence:** `logs/system/raspberry-pi/2026-12-16_capture_validation.txt`

**Limitation:** This test validates basic packet capture functionality only. Ethernet-based capture of mirrored traffic through the Cisco switch requires separate validation.