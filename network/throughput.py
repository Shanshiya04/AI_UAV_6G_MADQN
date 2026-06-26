"""
throughput.py

Calculate user throughput using Shannon Capacity.
"""

import math


class ThroughputCalculator:

    def __init__(self):
        pass

    def calculate(self, bandwidth_mhz, sinr_db):
        """
        bandwidth_mhz : MHz
        sinr_db       : dB

        Returns throughput in Mbps.
        """

        # Convert dB to linear
        sinr_linear = 10 ** (sinr_db / 10)

        throughput = bandwidth_mhz * math.log2(1 + sinr_linear)

        return round(throughput, 2)