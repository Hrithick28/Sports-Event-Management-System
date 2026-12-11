"""Unit and integration tests covering core DSA, services, and Flask routes."""

import os
import tempfile
import unittest

from app import create_app
from core import LinkedList, PriorityQueue, linear_filter_records


class TestCoreDSA(unittest.TestCase):
    def test_linked_list_preserves_insertion_order(self):
        ll = LinkedList()
        ll.append(["101", "Alice", "Cricket"])
        ll.append(["102", "Bob", "Football"])
        self.assertEqual(
            ll.to_list(),
            [["101", "Alice", "Cricket"], ["102", "Bob", "Football"]],
        )

    def test_priority_queue_orders_highest_wins_first(self):
        pq = PriorityQueue()
        pq.push("1", "PlayerA", "Cricket", 3)
        pq.push("2", "PlayerB", "Cricket", 12)
        pq.push("3", "PlayerC", "Cricket", 7)
        ranked = [(-item[0], item[1]) for item in pq.get_sorted()]
        self.assertEqual(ranked, [(12, "2"), (7, "3"), (3, "1")])

    def test_linear_filter_records_by_id_or_name(self):
        rows = [
            ["101", "Alpha", "a@example.com", "Cricket", "5"],
            ["102", "Beta", "b@example.com", "Football", "8"],
            ["103", "Gamma", "c@example.com", "Badminton", "4"],
        ]
        after_id = linear_filter_records(rows, delete_id="102")
        self.assertEqual([r[0] for r in after_id], ["101", "103"])
        after_name = linear_filter_records(after_id, delete_name="gamma")
        self.assertEqual([r[0] for r in after_name], ["101"])


class TestWebApplication(unittest.TestCase):
    def setUp(self):
        self.tmp_dir = tempfile.TemporaryDirectory()
        self.app = create_app(data_dir=self.tmp_dir.name)
        self.client = self.app.test_client()

    def tearDown(self):
        self.tmp_dir.cleanup()

    def test_home_and_event_details(self):
        res = self.client.get("/")
        self.assertEqual(res.status_code, 200)
        self.assertIn(b"Sports Event &amp; Student Management System", res.data)

        ev = self.client.get("/event/0")
        self.assertEqual(ev.status_code, 200)
        self.assertIn(b"Cricket", ev.data)

        missing = self.client.get("/event/999")
        self.assertEqual(missing.status_code, 404)

    def test_student_participation_team_and_pdf_exports(self):
        self.client.post(
            "/add",
            data={
                "id": "S1", "name": "Athlete One", "age": "19", "gender": "M",
                "height": "175", "weight": "68", "dept": "AI", "year": "1",
                "sport": "Cricket", "stamina": "9", "wins": "10", "injury": "None",
            },
        )
        self.client.post(
            "/add_participation",
            data={
                "pid": "S1", "pname": "Athlete One", "pemail": "s1@example.com",
                "psport": "Cricket", "pwins": "10",
            },
        )
        self.client.post(
            "/add_team",
            data={"tid": "S1", "tname": "Athlete One", "tsport": "Cricket", "twins": "10"},
        )
        self.client.post(
            "/add_team",
            data={"tid": "S2", "tname": "Athlete Two", "tsport": "Cricket", "twins": "15"},
        )

        team_page = self.client.get("/generate_team/Cricket")
        self.assertEqual(team_page.status_code, 200)
        self.assertIn(b"Athlete Two", team_page.data)
        self.assertLess(team_page.data.index(b"Athlete Two"), team_page.data.index(b"Athlete One"))

        for route in ["/download", "/download_part", "/download_team", "/download_selected_team/Cricket"]:
            pdf_res = self.client.get(route)
            self.assertEqual(pdf_res.status_code, 200)
            self.assertTrue(pdf_res.data.startswith(b"%PDF"))
            pdf_res.close()

        self.client.post("/delete_student", data={"delete_id": "S1", "delete_name": ""})
        home = self.client.get("/")
        self.assertNotIn(b"s1@example.com", home.data)


if __name__ == "__main__":
    unittest.main()
