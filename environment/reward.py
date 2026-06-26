"""
reward.py

Reward calculation for MADQN.
"""


class RewardCalculator:

    def __init__(self):

        self.user_weight = 10

        self.throughput_weight = 0.5

        self.energy_weight = 0.2

        self.latency_weight = 0.3

    ###########################################################

    def calculate(self, world):

        total_reward = 0

        for uav in world.uavs:

            users = len(uav.connected_users)

            throughput = 0

            latency = 0

            for user in world.users:

                if user.connected_uav == uav.id:

                    throughput += user.throughput

                    latency += user.latency

            reward = (

                self.user_weight * users

                + self.throughput_weight * throughput

                - self.energy_weight * (100 - uav.energy)

                - self.latency_weight * latency

            )

            uav.total_reward = reward

            total_reward += reward

        return total_reward