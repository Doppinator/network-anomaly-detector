import argparse
from itertools import chain

from ids.capture import read_pcap
from ids.windows import aggregate_windows

"""This script is the entry point for the IDS. It reads a PCAP capturefile, collates packet data into time windows, 
    and prints statistics for each second of the experiment."""


def main():
    # Set up command-line argument parsing
    parser = argparse.ArgumentParser(description="Lightweight Layer 2 anomaly detector")
    # Add a CLI argument for the PCAP file path
    parser.add_argument("pcap", help="Path to the PCAP file")
    # Add an argument for the experiment duration in seconds
    parser.add_argument(
        "--duration", type=int, default=60, help="Experiment duration in seconds"
    )
    # Parse the command-line arguments
    args = parser.parse_args()
    # Read packet features from the PCAP file
    packets = read_pcap(args.pcap)

    first_packet = next(packets, None)
    # If no packets are found, print a message and exit
    if first_packet is None:
        print("No supported Ethernet packets found.")
        return

    start_time = first_packet.timestamp
    # Aggregate packets into time windows based on the specified duration
    windows = aggregate_windows(
        chain([first_packet], packets),
        start_time=start_time,
        duration_seconds=args.duration,
    )

    print("Second | Total | ARP | Requests | Replies | Broadcast | MACs")
    # Print a separator line for better readability
    print("-" * 60)
    # Iterate through the aggregated windows and print the results for each second
    for second, window in enumerate(windows):
        print(
            f"{second:6} | "
            f"{window.total_packets:5} | "
            f"{window.arp_packets:3} | "
            f"{window.arp_requests:8} | "
            f"{window.arp_replies:7} | "
            f"{window.broadcast_packets:9} | "
            f"{window.unique_source_macs:4}"
        )


if __name__ == "__main__":
    main()
