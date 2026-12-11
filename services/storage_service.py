"""CSV persistence layer backed by LinkedList traversal and linear search deletion."""

import csv
import os

from core import LinkedList, linear_filter_records

STUDENT_HEADERS = [
    "ID", "Name", "Age", "Gender", "Height", "Weight",
    "Dept", "Year", "Sport", "Stamina", "Wins", "Injury",
]
PARTICIPATION_HEADERS = ["StudentID", "Name", "Email", "Sport", "Wins"]


class StorageService:
    """Manages CSV read/write operations for student profiles and participation records."""

    def __init__(self, data_dir: str):
        self.data_dir = data_dir
        os.makedirs(self.data_dir, exist_ok=True)
        self.students_file = os.path.join(self.data_dir, "students.csv")
        self.participation_file = os.path.join(self.data_dir, "participation.csv")
        self._ensure_file(self.students_file, STUDENT_HEADERS)
        self._ensure_file(self.participation_file, PARTICIPATION_HEADERS)

    @staticmethod
    def _ensure_file(path: str, headers: list[str]) -> None:
        if not os.path.exists(path):
            with open(path, "w", newline="", encoding="utf-8") as f:
                csv.writer(f).writerow(headers)

    @staticmethod
    def _read_rows(path: str) -> list[list[str]]:
        rows = []
        with open(path, "r", newline="", encoding="utf-8") as f:
            reader = csv.reader(f)
            next(reader, None)
            for row in reader:
                rows.append(row)
        return rows

    def list_students(self) -> list[list[str]]:
        """Return all stored student profile rows."""
        return self._read_rows(self.students_file)

    def add_student(self, row: list[str]) -> None:
        """Append a student profile row in O(1) amortized time."""
        with open(self.students_file, "a", newline="", encoding="utf-8") as f:
            csv.writer(f).writerow(row)

    def clear_students(self) -> None:
        """Reset students CSV to header only."""
        with open(self.students_file, "w", newline="", encoding="utf-8") as f:
            csv.writer(f).writerow(STUDENT_HEADERS)

    def list_participation(self) -> list[list[str]]:
        """Load participation rows into a custom LinkedList and return traversed items."""
        linked_list = LinkedList()
        for row in self._read_rows(self.participation_file):
            linked_list.append(row)
        return linked_list.to_list()

    def add_participation(self, row: list[str]) -> None:
        """Append a participation registration row."""
        with open(self.participation_file, "a", newline="", encoding="utf-8") as f:
            csv.writer(f).writerow(row)

    def clear_participation(self) -> None:
        """Reset participation CSV to header only."""
        with open(self.participation_file, "w", newline="", encoding="utf-8") as f:
            csv.writer(f).writerow(PARTICIPATION_HEADERS)

    def delete_participation(self, delete_id: str = "", delete_name: str = "") -> None:
        """Delete matching participation rows using linear search and persist."""
        existing = self._read_rows(self.participation_file)
        remaining = linear_filter_records(existing, delete_id=delete_id, delete_name=delete_name)
        with open(self.participation_file, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(PARTICIPATION_HEADERS)
            writer.writerows(remaining)
