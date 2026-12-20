from collections.abc import Iterable
from dataclasses import dataclass, field

from ids.features import PacketFeatures


@dataclass
class WindowFeatures:
    """Aggregated traffic statistics for one observation window."""

    # Define the data types for each attribute in the WindowFeatures dataclass
    start_time: float
    duration: float = 1.0

    total_packets: int = 0
    arp_packets: int = 0
    arp_requests: int = 0
    arp_replies: int = 0
    broadcast_packets: int = 0

    source_macs: set[str] = field(default_factory=set)

    @property
    def unique_source_macs(self) -> int:
        return len(self.source_macs)

    @property
    def packets_per_second(self) -> float:
        return self.total_packets / self.duration

    @property
    def arp_packets_per_second(self) -> float:
        return self.arp_packets / self.duration

    def add_packet(self, features: PacketFeatures) -> None:
        """Update statistics using individual packet features."""

        self.total_packets += 1
        self.source_macs.add(features.source_mac.lower())

        if features.is_broadcast:  # Check if the packet is a broadcast packet
            self.broadcast_packets += 1  # Increment the broadcast packet count

        if features.is_arp:  # Check if the packet is an ARP packet
            self.arp_packets += 1  # Increment the ARP packet count

            if (
                features.arp_operation == 1
            ):  # Check if the ARP operation is a request (1)
                self.arp_requests += 1  # Increment the ARP request count

            elif (
                features.arp_operation == 2
            ):  # Check if the ARP operation is a reply (2)
                self.arp_replies += 1  # Increment the ARP reply count


def aggregate_windows(
    packets: Iterable[PacketFeatures], start_time: float, duration_seconds: int
) -> list[WindowFeatures]:
    """Aggregate packet features into one-second windows."""

    if duration_seconds <= 0:
        raise ValueError("Duration must be positive")

    windows = [
        WindowFeatures(start_time=start_time + second)
        for second in range(duration_seconds)
    ]

    for packet in packets:
        # Calculate the elapsed time since the start of the observation period
        elapsed = packet.timestamp - start_time

        if not 0 <= elapsed < duration_seconds:
            continue

        window_index = int(elapsed)

        windows[window_index].add_packet(packet)

    return windows
