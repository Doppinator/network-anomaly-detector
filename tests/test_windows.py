import unittest

from scapy.layers.l2 import Ether, ARP

from ids.features import extract_features
from ids.windows import aggregate_windows


class WindowAggregationTests(unittest.TestCase):

    def test_packet_aggregation(self):

        packets = []

        for timestamp in [1000.1, 1000.5, 1002.3]:

            packet = Ether(
                src="02:00:00:00:00:01",
                dst="ff:ff:ff:ff:ff:ff"
            ) / ARP(
                op=1,
                psrc="192.168.1.10",
                pdst="192.168.1.1"
            )

            packet.time = timestamp

            features = extract_features(packet)

            assert features is not None

            packets.append(features)

        windows = aggregate_windows(
            packets,
            start_time=1000.0,
            duration_seconds=3
        )

        self.assertEqual(len(windows), 3)

        self.assertEqual(windows[0].total_packets, 2)
        self.assertEqual(windows[0].arp_requests, 2)
        self.assertEqual(windows[0].broadcast_packets, 2)
        self.assertEqual(windows[0].unique_source_macs, 1)

        self.assertEqual(windows[1].total_packets, 0)

        self.assertEqual(windows[2].total_packets, 1)


if __name__ == "__main__":
    unittest.main()