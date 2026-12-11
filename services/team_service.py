"""Priority-queue team selection service."""

from core import PriorityQueue
from .events_catalog import TEAM_LIMITS


class TeamService:
    """Manages merit-based team selection per sport using a max-heap PriorityQueue."""

    def __init__(self):
        self.queue = PriorityQueue()
        self.selected_teams: dict[str, list[list]] = {sport: [] for sport in TEAM_LIMITS}

    def add_candidate(self, student_id: str, name: str, sport: str, wins: int | str) -> None:
        """Push a candidate into the priority queue ordered by wins."""
        self.queue.push(student_id, name, sport, wins)

    def get_ranked_candidates(self) -> list[dict]:
        """Return all queued candidates sorted from highest wins to lowest."""
        return [
            {
                "wins": -item[0],
                "student_id": item[1],
                "name": item[2],
                "sport": item[3],
            }
            for item in self.queue.get_sorted()
        ]

    def generate_team(self, sport_name: str) -> list[list]:
        """Select up to TEAM_LIMITS[sport_name] highest-win candidates for the given sport."""
        limit = TEAM_LIMITS.get(sport_name, 11)
        selected = []

        for item in self.queue.get_sorted():
            wins, student_id, name, sport = -item[0], item[1], item[2], item[3]
            if sport.strip().lower() == sport_name.strip().lower():
                selected.append([student_id, name, sport, wins])
                if len(selected) == limit:
                    break

        self.selected_teams[sport_name] = selected
        return selected

    def get_selected_team(self, sport_name: str) -> list[list]:
        """Return the cached selected team roster for sport_name."""
        return self.selected_teams.get(sport_name, [])

    def clear_selected_team(self, sport_name: str) -> None:
        """Clear the cached selected team roster for sport_name."""
        self.selected_teams[sport_name] = []
