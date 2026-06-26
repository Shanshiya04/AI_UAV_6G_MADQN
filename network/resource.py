"""
resource.py

Dynamic bandwidth allocation.
"""

class ResourceAllocator:

    def __init__(self,
                 total_bandwidth=100):

        self.total_bandwidth = total_bandwidth

    ##################################################

    def allocate(self, uav):

        """
        Allocate equal bandwidth
        to every connected user.
        """

        num_users = len(uav.connected_users)

        if num_users == 0:

            return {}

        bandwidth = self.total_bandwidth / num_users

        allocation = {}

        for user_id in uav.connected_users:

            allocation[user_id] = bandwidth

        return allocation