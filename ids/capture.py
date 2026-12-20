from collections.abc import Iterator

from scapy.utils import PcapReader

from ids.features import PacketFeatures, extract_features


def read_pcap(file_path: str) -> Iterator[PacketFeatures]:
    """Read packet features from a PCAP file."""

    with PcapReader(file_path) as reader:
        for packet in reader:
            features = extract_features(packet)

            if features is not None:
                yield features
