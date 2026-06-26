"""
sinr.py

Signal to Interference plus Noise Ratio calculation.
"""

import math


class SINRCalculator:

    def __init__(self, noise_power=-90):
        """
        noise_power in dBm
        """
        self.noise_power = noise_power

    ############################################################

    def dbm_to_mw(self, dbm):
        """
        Convert dBm to milliwatts.
        """
        return 10 ** (dbm / 10)

    ############################################################

    def mw_to_db(self, mw):
        """
        Convert milliwatts to dB.
        """
        if mw <= 0:
            return -100

        return 10 * math.log10(mw)

    ############################################################

    def calculate(self,
                  serving_power,
                  interference_powers):

        """
        Calculate SINR.

        serving_power : received power from selected UAV

        interference_powers : list of powers from other UAVs
        """

        signal = self.dbm_to_mw(serving_power)

        noise = self.dbm_to_mw(self.noise_power)

        interference = 0

        for power in interference_powers:

            interference += self.dbm_to_mw(power)

        sinr = signal / (noise + interference)

        return 10 * math.log10(sinr)