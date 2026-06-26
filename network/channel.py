"""
channel.py

Wireless channel calculations.
"""

import math


class WirelessChannel:

    def __init__(self,
                 frequency=2.4e9,
                 noise_power=-90):

        self.frequency = frequency
        self.noise_power = noise_power

    ############################################################

    def distance(self, uav, user):
        """
        3D distance between UAV and User
        """

        return math.sqrt(
            (uav.x - user.x) ** 2 +
            (uav.y - user.y) ** 2 +
            (uav.z) ** 2
        )

    ############################################################

    def path_loss(self, distance):

        """
        Free Space Path Loss (FSPL)

        Result in dB
        """

        if distance <= 1:
            distance = 1

        frequency_mhz = self.frequency / 1e6

        distance_km = distance / 1000

        loss = (

            32.44 +

            20 * math.log10(distance_km) +

            20 * math.log10(frequency_mhz)

        )

        return loss

    ############################################################

    def received_power(self, tx_power, path_loss):

        """
        Received power (dBm)
        """

        return tx_power - path_loss

    ############################################################

    def channel_gain(self, path_loss):

        """
        Convert dB path loss to linear gain
        """

        return 10 ** (-path_loss / 10)