"""
metrics.py

Network performance metrics.
"""


class NetworkMetrics:

    def calculate(self, world):

        users = world.users

        uavs = world.uavs

        avg_sinr = sum(u.sinr for u in users) / len(users)

        avg_tp = sum(u.throughput for u in users) / len(users)

        avg_latency = sum(u.latency for u in users) / len(users)

        coverage = (

            len([u for u in users if u.connected])

            / len(users)

        ) * 100

        avg_energy = (

            sum(u.energy for u in uavs)

            / len(uavs)

        )

        return {

            "Average SINR": avg_sinr,

            "Average Throughput": avg_tp,

            "Average Latency": avg_latency,

            "Coverage": coverage,

            "Average Energy": avg_energy

        }