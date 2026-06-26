"""
association.py

Associate every user with the UAV
that gives the highest received power.
"""
from network.resource import ResourceAllocator
from environment import user
from network.throughput import ThroughputCalculator
from network.channel import WirelessChannel
from network.sinr import SINRCalculator


class UserAssociation:

    def __init__(self):

        self.channel = WirelessChannel()

        self.sinr = SINRCalculator()
        self.throughput = ThroughputCalculator()
        self.resource = ResourceAllocator()

    ########################################################

    def associate(self, world):

        """
        Connect every user to best UAV.
        """

        world.clear_connections()

        for user in world.users:

            received_powers = []

            # -----------------------------------
            # Calculate received power
            # from every UAV
            # -----------------------------------

            for uav in world.uavs:

                d = self.channel.distance(uav, user)

                loss = self.channel.path_loss(d)

                power = self.channel.received_power(
                    uav.power,
                    loss
                )

                received_powers.append(power)

            # -----------------------------------
            # Best UAV
            # -----------------------------------

            best_power = max(received_powers)

            best_index = received_powers.index(best_power)

            best_uav = world.uavs[best_index]

            # -----------------------------------
            # Interference
            # -----------------------------------

            interference = received_powers.copy()

            interference.remove(best_power)

            sinr = self.sinr.calculate(
                best_power,
                interference
            )

            # -----------------------------------
            # Connect User
            # -----------------------------------

            user.connect(best_uav.id)

            # Simple bandwidth allocation
            bandwidth = 20

            throughput = self.throughput.calculate(
                bandwidth,
                sinr
            )

            latency = max(1, 20 - sinr)

            user.update_network_info(
                sinr,
                bandwidth,
                throughput,
                latency
            )
            best_uav.add_user(user.id)
            # Allocate bandwidth for every UAV

        for uav in world.uavs:

            allocation = self.resource.allocate(uav)

            for user in world.users:

                if user.id in allocation:

                    bandwidth = allocation[user.id]

                    throughput = self.throughput.calculate(
                        bandwidth,
                        user.sinr
                    )

                    latency = max(
                        1,
                        25-user.sinr
                    )

                    user.bandwidth = bandwidth

                    user.throughput = throughput

                    user.latency = latency