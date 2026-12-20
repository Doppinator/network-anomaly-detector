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
