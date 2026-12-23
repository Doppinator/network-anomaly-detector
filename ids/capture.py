from collections.abc import Iterator

from scapy.utils import PcapReader

from ids.features import PacketFeatures, extract_features

"""Read packet features from a PCAP capture file. This function uses Scapy's PcapReader to read packets 
from the specified PCAP file and extracts relevant features from each packet using the extract_features function. 
It returns PacketFeatures instances for each valid packet found in the capture file."""


def read_pcap(file_path: str) -> Iterator[PacketFeatures]:
    """Read packet features from a PCAP file."""

    with PcapReader(file_path) as reader:
        for packet in reader:
            features = extract_features(packet)

            if features is not None:
                yield features
