"""
uav.py

Defines the UAV (Drone) class used in the simulation.
"""

import math
from config import (
    UAV_ALTITUDE,
    MAX_POWER,
    MAX_BANDWIDTH,
    MAX_SPEED,
    COMMUNICATION_RANGE,
    WORLD_WIDTH,
    WORLD_HEIGHT
)


class UAV:
    """
    Represents a single UAV.
    """

    def __init__(self, uav_id, x, y):

        self.id = uav_id

        # Position
        self.x = float(x)
        self.y = float(y)
        self.z = float(UAV_ALTITUDE)

        # Communication
        self.power = MAX_POWER
        self.bandwidth = MAX_BANDWIDTH
        self.coverage_radius = COMMUNICATION_RANGE

        # Status
        self.energy = 100.0
        self.connected_users = []

        self.total_reward = 0

    ##############################################################

    def get_position(self):
        return (self.x, self.y, self.z)

    ##############################################################

    def reset_connections(self):
        self.connected_users = []

    ##############################################################

    def add_user(self, user_id):

        if user_id not in self.connected_users:
            self.connected_users.append(user_id)

    ##############################################################

    def move(self, dx, dy):

        self.x += dx
        self.y += dy

        # Stay inside world

        self.x = max(0, min(self.x, WORLD_WIDTH))
        self.y = max(0, min(self.y, WORLD_HEIGHT))

        # Energy Consumption

        distance = math.sqrt(dx ** 2 + dy ** 2)

        self.energy -= distance * 0.02

        if self.energy < 0:
            self.energy = 0

    ##############################################################

    def move_up(self):

        self.move(0, MAX_SPEED)

    ##############################################################

    def move_down(self):

        self.move(0, -MAX_SPEED)

    ##############################################################

    def move_left(self):

        self.move(-MAX_SPEED, 0)

    ##############################################################

    def move_right(self):

        self.move(MAX_SPEED, 0)

    ##############################################################

    def hover(self):
        pass

    ##############################################################

    def distance_to(self, user):

        return math.sqrt(

            (self.x - user.x) ** 2 +

            (self.y - user.y) ** 2
        )

    ##############################################################

    def is_user_in_range(self, user):

        return self.distance_to(user) <= self.coverage_radius

    ##############################################################

    def get_state(self):

        """
        State used later by MADQN.
        """

        return [

            self.x,

            self.y,

            self.z,

            self.energy,

            len(self.connected_users),

            self.power,

            self.bandwidth

        ]

    ##############################################################

    def __str__(self):

        return (
            f"UAV {self.id} | "
            f"Position=({self.x:.1f}, {self.y:.1f}, {self.z:.1f}) | "
            f"Energy={self.energy:.1f}% | "
            f"Users={len(self.connected_users)}"
        )