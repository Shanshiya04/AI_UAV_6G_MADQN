"""
user.py

Defines a ground user in the UAV communication network.
"""


from network import throughput


class User:
    """
    Represents a mobile user.
    """

    def __init__(self, user_id, x, y):

        self.id = user_id

        # Position
        self.x = float(x)
        self.y = float(y)

        # Communication Information
        self.connected_uav = None

        self.sinr = 0.0

        self.data_rate = 0.0

        self.resource_blocks = 0
        self.bandwidth = 0.0

        self.throughput = 0.0

        self.latency = 0.0

        self.connected = False

    ##########################################################

    def get_position(self):

        return (self.x, self.y)

    ##########################################################

    def connect(self, uav_id):

        self.connected = True

        self.connected_uav = uav_id

    ##########################################################

    def disconnect(self):

        self.connected = False

        self.connected_uav = None

        self.sinr = 0

        self.data_rate = 0

        self.resource_blocks = 0

        self.latency = 0

    ##########################################################

    def update_network_info(
        self,
        sinr,
        bandwidth,
        throughput,
        latency):

        self.sinr = float(sinr)

        self.bandwidth = float(bandwidth)

        self.throughput = float(throughput)

        self.latency = float(latency)

    ##########################################################

    def get_state(self):

        """
        Returns the current user state.
        """

        return [

            self.x,

            self.y,

            self.sinr,

            self.data_rate,

            self.latency,

            self.connected

        ]

    ##########################################################

    def __str__(self):

        if self.connected:

            return (

                f"User {self.id} | "

                f"Position=({self.x:.1f}, {self.y:.1f}) | "

                f"Connected UAV={self.connected_uav} | "

                f"Throughput={self.throughput:.2f} Mbps"

            )

        else:

            return (

                f"User {self.id} | "

                f"Position=({self.x:.1f}, {self.y:.1f}) | "

                f"Not Connected"

            )