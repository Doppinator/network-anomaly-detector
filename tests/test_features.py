# Unit tests for feature extraction from packets

import unittest

from scapy.layers.inet import IP
from scapy.layers.l2 import ARP, Ether

from ids.features import extract_features


class FeatureExtractionTests(unittest.TestCase):
    # Test feature extraction for an ARP request packet
    def test_arp_request(self):
        # Create sample ARP request packet with Ethernet header
        packet = Ether(src="02:00:00:00:00:01", dst="ff:ff:ff:ff:ff:ff") / ARP(
            op=1, psrc="192.168.1.10", pdst="192.168.1.1"
        )
        # Extract features from sample packet
        features = extract_features(packet)

        assert features is not None  # Check that features were extracted successfully

        self.assertTrue(features.is_arp)  # Set packet type to ARP
        self.assertTrue(features.is_broadcast)  # Set broadcast flag to True
        self.assertEqual(features.arp_operation, 1)  # Set ARP operation to 1 (request)
        self.assertEqual(features.arp_source_ip, "192.168.1.10")  # Set ARP source IP
        self.assertEqual(features.arp_target_ip, "192.168.1.1")  # Set ARP target IP

    # Test feature extraction for a non-Ethernet packet (IP packet)
    def test_non_ethernet_packet(
        self,
    ):  # Set packet type to non-Ethernet (IP)
        packet = IP(dst="192.168.1.1")
        # Extract features (should return none as not ethernet)
        features = extract_features(packet)

        assert features is None


if __name__ == "__main__":
    unittest.main()
