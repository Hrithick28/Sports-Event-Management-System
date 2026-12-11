"""Flask HTTP routes delegating business logic to services."""

import os
from flask import Blueprint, redirect, render_template, request, send_file
from reportlab.lib import colors

from services import (
    SPORTS_EVENTS,
    StorageService,
    TeamService,
    build_table_pdf,
    get_event_by_id,
)
from services.storage_service import PARTICIPATION_HEADERS, STUDENT_HEADERS


def create_blueprint(storage: StorageService, team_service: TeamService) -> Blueprint:
    """Create and configure the main web Blueprint."""
    bp = Blueprint("main", __name__)

    @bp.route("/")
    def home():
        return render_template(
            "index.html",
            events=SPORTS_EVENTS,
            students=storage.list_students(),
            participation=storage.list_participation(),
            ranked_candidates=team_service.get_ranked_candidates(),
        )

    @bp.route("/event/<int:event_id>")
    def event_details(event_id: int):
        event = get_event_by_id(event_id)
        if event is None:
            return "Event not found", 404
        return render_template("event_details.html", event=event)

    @bp.route("/add", methods=["POST"])
    def add_student():
        row = [
            request.form.get("id", ""),
            request.form.get("name", ""),
            request.form.get("age", ""),
            request.form.get("gender", ""),
            request.form.get("height", ""),
            request.form.get("weight", ""),
            request.form.get("dept", ""),
            request.form.get("year", ""),
            request.form.get("sport", ""),
            request.form.get("stamina", ""),
            request.form.get("wins", ""),
            request.form.get("injury", ""),
        ]
        storage.add_student(row)
        return redirect("/")

    @bp.route("/clear")
    def clear_students():
        storage.clear_students()
        return redirect("/")

    @bp.route("/add_participation", methods=["POST"])
    def add_participation():
        row = [
            request.form.get("pid", ""),
            request.form.get("pname", ""),
            request.form.get("pemail", ""),
            request.form.get("psport", ""),
            request.form.get("pwins", ""),
        ]
        storage.add_participation(row)
        return redirect("/")

    @bp.route("/clear_part")
    def clear_participation():
        storage.clear_participation()
        return redirect("/")

    @bp.route("/delete_student", methods=["POST"])
    def delete_student():
        storage.delete_participation(
            delete_id=request.form.get("delete_id", ""),
            delete_name=request.form.get("delete_name", ""),
        )
        return redirect("/")

    @bp.route("/add_team", methods=["POST"])
    def add_team():
        team_service.add_candidate(
            request.form.get("tid", ""),
            request.form.get("tname", ""),
            request.form.get("tsport", ""),
            request.form.get("twins", 0),
        )
        return redirect("/")

    @bp.route("/generate_team/<sport>")
    def generate_team_route(sport: str):
        team = team_service.generate_team(sport)
        return render_template("selected_team.html", sport=sport, team=team)

    @bp.route("/clear_selected_team/<sport>")
    def clear_selected_team(sport: str):
        team_service.clear_selected_team(sport)
        return redirect("/")

    @bp.route("/download")
    def download_students():
        pdf_path = os.path.join(storage.data_dir, "students_report.pdf")
        build_table_pdf(pdf_path, STUDENT_HEADERS, storage.list_students(), header_color=colors.red)
        return send_file(pdf_path, as_attachment=True)

    @bp.route("/download_part")
    def download_participation():
        pdf_path = os.path.join(storage.data_dir, "participation_report.pdf")
        build_table_pdf(pdf_path, PARTICIPATION_HEADERS, storage.list_participation(), header_color=colors.red)
        return send_file(pdf_path, as_attachment=True)

    @bp.route("/download_team")
    def download_team():
        pdf_path = os.path.join(storage.data_dir, "team_selection_report.pdf")
        rows = [
            [c["student_id"], c["name"], c["sport"], c["wins"]]
            for c in team_service.get_ranked_candidates()
        ]
        build_table_pdf(
            pdf_path,
            ["StudentID", "Name", "Sport", "Wins"],
            rows,
            header_color=colors.green,
            center_align=True,
        )
        return send_file(pdf_path, as_attachment=True)

    @bp.route("/download_selected_team/<sport>")
    def download_selected_team(sport: str):
        pdf_path = os.path.join(storage.data_dir, f"{sport}_team.pdf")
        team = team_service.get_selected_team(sport)
        build_table_pdf(
            pdf_path,
            ["StudentID", "Name", "Sport", "Wins"],
            team,
            header_color=colors.blue,
            center_align=True,
        )
        return send_file(pdf_path, as_attachment=True)

    return bp
