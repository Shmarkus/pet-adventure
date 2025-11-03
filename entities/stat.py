"""
Stat - A game statistic (hunger, happiness, etc.)
==================================================
Manages a numeric value with bounds and decay.
"""

import time


class Stat:
    """
    A statistic with min/max bounds.

    Examples: hunger, happiness
    """

    def __init__(self, value, min_val=0, max_val=100):
        """
        Create a stat.

        Args:
            value: Initial value
            min_val: Minimum value (default 0)
            max_val: Maximum value (default 100)
        """
        self.value = value
        self.min = min_val
        self.max = max_val

    def change(self, amount):
        """
        Change the stat by an amount.

        Automatically clamps to min/max.

        Args:
            amount: Amount to change (can be negative)
        """
        self.value = max(self.min, min(self.max, self.value + amount))

    def set(self, value):
        """Set stat to a specific value (clamped)"""
        self.value = max(self.min, min(self.max, value))

    def is_empty(self):
        """Check if stat is at minimum"""
        return self.value <= self.min

    def is_full(self):
        """Check if stat is at maximum"""
        return self.value >= self.max

    def get_percentage(self):
        """Get stat as percentage (0.0 to 1.0)"""
        return (self.value - self.min) / (self.max - self.min)


class DecayingStat(Stat):
    """
    A stat that decreases over time.

    Examples: hunger (decreases), happiness (decreases)
    """

    def __init__(self, value, min_val=0, max_val=100, decay_rate=1.0):
        """
        Create a decaying stat.

        Args:
            value: Initial value
            min_val: Minimum value
            max_val: Maximum value
            decay_rate: Seconds between each -1 decrease
        """
        super().__init__(value, min_val, max_val)
        self.decay_rate = decay_rate
        self.last_decay_time = time.time()

    def update(self, dt):
        """
        Update the stat (call every frame).

        Args:
            dt: Delta time (time since last frame)
        """
        current_time = time.time()
        time_since_decay = current_time - self.last_decay_time

        if time_since_decay >= self.decay_rate:
            self.change(-1)
            self.last_decay_time = current_time
