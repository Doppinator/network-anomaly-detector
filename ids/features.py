from dataclasses import dataclass

from scapy.layers.l2 import ARP, Ether


@dataclass
class PacketFeatures:
    """Relevant information extracted from a network packet."""

    # Define the data types for each attribute in the PacketFeatures dataclass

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
    # Extract the Ethernet layer from the packet
    ethernet = packet[Ether]
    # Create a PacketFeatures instance with the extracted information
    features = PacketFeatures(
        timestamp=float(packet.time),
        source_mac=ethernet.src,
        destination_mac=ethernet.dst,
        is_broadcast=ethernet.dst.lower() == "ff:ff:ff:ff:ff:ff",
        is_arp=ARP in packet,
    )

    # Extract additional information if this is an ARP packet
    if features.is_arp:
        # Extract the ARP layer from the packet
        arp = packet[ARP]
        # Populate the ARP-related fields in the PacketFeatures instance
        features.arp_operation = int(arp.op)
        features.arp_source_ip = arp.psrc
        features.arp_target_ip = arp.pdst

    return features
