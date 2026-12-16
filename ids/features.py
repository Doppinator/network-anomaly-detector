from dataclasses import dataclass

from scapy.layers.l2 import ARP, Ether


@dataclass
class PacketFeatures:
    """Relevant information extracted from a network packet."""

    timestamp: float
    source_mac: str
    destination_mac: str
    is_broadcast: bool
    is_arp: bool
    arp_operation: int | None = None
    arp_source_ip: str | None = None
    arp_target_ip: str | None = None


def extract_features(packet) -> PacketFeatures | None:
    """Extract Ethernet and ARP features from a captured packet."""

    # Ignore packets without an Ethernet layer
    if Ether not in packet:
        return None

    ethernet = packet[Ether]

    features = PacketFeatures(
        timestamp=float(packet.time),
        source_mac=ethernet.src,
        destination_mac=ethernet.dst,
        is_broadcast=ethernet.dst.lower() == "ff:ff:ff:ff:ff:ff",
        is_arp=ARP in packet,
    )

    # Extract additional information if this is an ARP packet
    if features.is_arp:
        arp = packet[ARP]

        features.arp_operation = int(arp.op)
        features.arp_source_ip = arp.psrc
        features.arp_target_ip = arp.pdst

    return features
