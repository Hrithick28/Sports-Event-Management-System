"""Max-heap Priority Queue implementation for merit-based team selection."""

import heapq


class PriorityQueue:
    """Priority queue backed by Python's binary heap, ordered by highest wins."""

    def __init__(self):
        self.heap = []

    def push(self, student_id: str, name: str, sport: str, wins: int | str) -> None:
        """Insert a player entry into the max-heap (negated wins) in O(log n) time."""
        heapq.heappush(self.heap, (-int(wins), student_id, name, sport))

    def get_sorted(self) -> list:
        """Return all entries ordered from highest wins to lowest in O(n log n) time."""
        return sorted(self.heap)

    def get_all_sorted(self) -> list:
        """Alias returning all entries sorted by priority."""
        return self.get_sorted()
