# Lightweight Layer-2 Intrusion Detection System

## Dissertation Project

**Comparative Evaluation of Lightweight Detection Strategies for Layer-2 Denial-of-Service Attacks in Controlled Environments**

- **Author:** John Dopping
- **Programme:** BSc (Hons) Network Engineering
- **Institution:** Blackpool and The Fylde College
- **Project status:** Active development and experimental validation

## Overview

This repository contains the development artefact, technical documentation and experimental evidence associated with a research project investigating lightweight intrusion detection strategies for Layer-2 denial-of-service (DoS) attacks, with a particular focus on the Address Resolution Protocol (ARP).

The project aims to evaluate the effectiveness and computational efficiency of different detection strategies in a controlled physical network environment, using affordable and accessible hardware.

The system is being developed in Python using Scapy, with a Raspberry Pi acting as a dedicated passive network monitoring sensor.

## Research Objectives

- Investigate detection strategies applicable to Layer-2 denial-of-service attacks.
- Develop a modular, lightweight intrusion detection system.
- Establish a reproducible physical network testbed.
- Compare detection strategies under normal and anomalous traffic conditions.
- Evaluate detection accuracy, response time and computational resource consumption.
- Assess the practical suitability of lightweight intrusion detection in resource-constrained environments.

## Detection Strategies

Three detection strategies are proposed for comparative evaluation.

| Strategy | Description | Status |
|---|---|---|
| Fixed packet-rate thresholds | Detect abnormal traffic rates using predefined thresholds. | Planned |
| Adaptive traffic baselines | Identify deviations from observed normal network behaviour. | Planned |
| Protocol-aware heuristics | Identify anomalous behaviour using Ethernet and ARP protocol characteristics. | Planned |

The strategies will operate on a shared traffic processing pipeline to support consistent and repeatable comparisons.

## System Architecture

```text
Network Traffic
       |
       v
Packet Capture / PCAP Ingestion
       |
       v
Packet Feature Extraction
       |
       v
Traffic Window Aggregation
       |
       v
Detection Strategies
       |
       v
Alerts and Evaluation Results
```

The architecture separates packet acquisition, feature extraction, traffic aggregation and detection logic into independent modules.

This separation allows multiple detection strategies to analyse equivalent network traffic characteristics.

## Current Functionality

- Offline Ethernet packet ingestion from PCAP files.
- Ethernet and ARP feature extraction.
- Source and destination MAC address identification.
- Broadcast frame identification.
- ARP operation and IP address extraction.
- One-second, non-overlapping traffic observation windows.
- Representation of inactive observation windows.
- Total packet and ARP packet counts.
- ARP request and reply counts.
- Broadcast packet counts.
- Unique source MAC address counts.
- Packet-rate calculation.
- Command-line output of aggregated traffic statistics.
- Automated unit testing.

Live IDS operation, detection logic and alert generation remain under development.

## Experimental Testbed

The research uses a physical switched Ethernet network to investigate detection strategies under controlled conditions.

| Component | Specification | Purpose |
|---|---|---|
| Network switch | Cisco Catalyst WS-C2960-24TT-L | Layer-2 switching and SPAN |
| IDS sensor | Raspberry Pi | Passive packet capture and analysis |
| Victim host | Intel Core i5-6400 desktop, Linux Mint | Normal traffic and experimental target |
| Traffic generator | Dell XPS 15, Fedora Linux | Controlled traffic generation and administration |

### Network Topology

```text
                  Network Gateway
                         |
                  Consumer Switch
                         |
                Cisco Catalyst 2960
                 /       |       \
                /        |        \
            Fa0/1      Fa0/2     Fa0/10
              |          |          |
          Victim PC   Fedora    Raspberry Pi
                      Laptop     IDS Sensor
                                     |
                              Wi-Fi Management
```

The Cisco switch provides Switch Port Analyser (SPAN) functionality, replicating ingress and egress traffic associated with the victim computer's switch port to the Raspberry Pi.

The Raspberry Pi uses separate interfaces for packet capture and remote administration:

- `eth0` — Dedicated passive capture interface without IP addressing.
- `wlan0` — Wireless management interface using DHCP.

## Experimental Evaluation

### Normal Traffic Scenarios

Proposed normal traffic conditions include:

- Idle network activity.
- File transfers.
- Streaming activity.
- Legitimate ARP requests and replies.

### Anomalous Traffic Scenarios

The primary research focus is ARP-based denial-of-service behaviour.

The final experimental scenarios will be established through literature review, feasibility testing and validation within the controlled network environment.

### Evaluation Metrics

The detection strategies will be evaluated using:

- Detection response time.
- True positives and true negatives.
- False positives and false negatives.
- Accuracy.
- Precision.
- Recall.
- F1 score.
- CPU utilisation.
- Memory utilisation.

## Requirements

- Python 3.13 or later (recommended).
- Scapy 2.7.0.
- Linux-based development or deployment environment.
- Ethernet PCAP files for offline analysis.

Additional hardware and software are required for physical network experimentation.

## Installation

Clone the repository:

```bash
git clone https://github.com/Doppinator/network-anomaly-detector.git
cd network-anomaly-detector
```

Create a Python virtual environment:

```bash
python3 -m venv .venv
```

Activate the virtual environment.

Bash:

```bash
source .venv/bin/activate
```

Fish:

```fish
source .venv/bin/activate.fish
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Usage

### Offline Traffic Analysis

Process an existing Ethernet PCAP file:

```bash
python -m ids.runner capture.pcap
```

Specify an observation duration:

```bash
python -m ids.runner capture.pcap --duration 60
```

The runner processes supported Ethernet packets and aggregates their characteristics into one-second observation windows, beginning at the timestamp of the first supported packet.

The following output illustrates the format of the aggregated statistics:

```text
Second | Total | ARP | Requests | Replies | Broadcast | MACs
------------------------------------------------------------
     0 |    12 |   2 |        1 |       1 |         1 |    2
     1 |     8 |   0 |        0 |       0 |         0 |    2
     2 |     0 |   0 |        0 |       0 |         0 |    0
```

These values are illustrative and do not represent experimental results.

### Automated Testing

Execute the unit tests from the repository root:

```bash
python -m unittest discover -s tests -v
```

## Repository Structure

```text
network-anomaly-detector/
├── ids/
│   ├── __init__.py
│   ├── capture.py
│   ├── features.py
│   ├── windows.py
│   ├── detectors.py
│   └── runner.py
├── tests/
│   ├── test_features.py
│   └── test_windows.py
├── docs/
│   └── testbed/
├── logs/
│   ├── experiments/
│   └── system/
├── DEVELOPMENT_LOG.md
├── requirements.txt
├── .gitignore
└── README.md
```

### Core Modules

| Module | Responsibility |
|---|---|
| `capture.py` | Offline PCAP ingestion |
| `features.py` | Extraction of Ethernet and ARP packet characteristics |
| `windows.py` | Aggregation of packet characteristics into observation windows |
| `detectors.py` | Proposed detection strategy implementation |
| `runner.py` | Command-line traffic processing workflow |

## Experimental Evidence

Experimental procedures, configuration records and results are maintained within the repository.

| Experiment ID | Description |
|---|---|
| [NET-001](logs/experiments/NET-001-span-negative-control/) | SPAN negative control |
| [NET-002](logs/experiments/NET-002-span-positive-control/) | SPAN positive control |

System configuration evidence is maintained in [`logs/system/`](logs/system/).

Laboratory equipment and network configuration documentation are maintained in [`docs/testbed/`](docs/testbed/).

Development decisions and implementation progress are recorded in the [Development Log](DEVELOPMENT_LOG.md).

## Development Roadmap

- [x] Initial packet inspection and protocol analysis
- [x] Modular IDS architecture
- [x] Ethernet and ARP feature extraction
- [x] Traffic window aggregation
- [x] Initial automated unit testing
- [x] Offline PCAP ingestion
- [x] Command-line traffic processing
- [x] Physical laboratory construction
- [x] Dedicated sensor capture interface
- [ ] Complete SPAN validation and evidence collection
- [ ] ARP traffic visibility validation
- [ ] Fixed threshold detection
- [ ] Adaptive baseline detection
- [ ] Protocol-aware detection
- [ ] Alert generation
- [ ] Normal traffic baseline collection
- [ ] Computational resource measurement
- [ ] Formal comparative experimental evaluation

## Project Origins

This repository originated from an earlier Python-based network packet inspection project.

The existing experience in packet capture, protocol inspection and modular software development informed the development of the dissertation artefact. Legacy packet inspection modules are retained during the transition to the new IDS architecture.

## Scope and Limitations

This project is a research prototype rather than a production-ready intrusion detection system.

Its primary purpose is to support the comparative evaluation of lightweight detection strategies under controlled experimental conditions.

Results obtained within the experimental testbed may not generalise to larger or more complex production networks.

## Ethical Use

All experimental traffic generation and security testing must be conducted exclusively within authorised, controlled network environments.

This project is intended for academic research, defensive network security and the evaluation of intrusion detection mechanisms.
