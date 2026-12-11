<div align="center">

# Sports Event & Student Management System
### Modular 4-Layer Flask Application Powered by Classical Data Structures & Algorithms

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-Web%20Framework-000000?style=flat-square&logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![ReportLab](https://img.shields.io/badge/ReportLab-PDF%20Exports-DC2626?style=flat-square)](services/pdf_service.py)
[![Architecture](https://img.shields.io/badge/Architecture-4--Layer%20Modular-0F766E?style=flat-square)](docs/ARCHITECTURE.md)
[![Tests](https://img.shields.io/badge/Tests-Unit%20%26%20Route%20Suite-16A34A?style=flat-square)](tests/test_architecture.py)

</div>

---

A clean, modular campus **Sports Event & Student Management System** built with **Python, Flask, ReportLab, and custom Data Structures & Algorithms** — refactored into cleanly separated **Core DSA**, **Services**, **Presentation**, and **Test** layers.

---

## Separated 4-Layer Architecture

Instead of coupling data structures, CSV storage, PDF generation, HTML templates, and HTTP routes in a single file, every concern is cleanly isolated:

```mermaid
flowchart LR
    UI["web/<br/>Routes, Jinja2 & CSS"] --> SVC["services/<br/>Storage, Team, Events & PDF"]
    SVC --> DSA["core/<br/>LinkedList, PriorityQueue & Search"]
    SVC --> DATA[("data/<br/>CSVs & PDF Reports")]
```

| Layer | Package | Responsibility |
|---|---|---|
| **Core DSA** | [`core/`](core/) | Pure, framework-free `LinkedList`, `PriorityQueue` (max-heap by wins), and `linear_filter_records` |
| **Services** | [`services/`](services/) | CSV persistence (`StorageService`), merit-based roster builder (`TeamService`), event catalog, and ReportLab PDF export |
| **Presentation** | [`web/`](web/) | Flask Blueprint routes (`routes.py`), Jinja2 HTML templates (`templates/`), and separated stylesheet (`static/css/style.css`) |
| **Tests** | [`tests/`](tests/) | Automated unit tests for DSA structures and end-to-end Flask route & PDF tests |

> Read the full breakdown and sequence diagrams in [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md).

---

## Core DSA Mapping & Complexity

| Feature | Data Structure / Algorithm | Complexity | Implementation |
|---|---|---|---|
| **Participation Records** | Singly `LinkedList` (`Node` traversal) | $O(n)$ traverse | [`core/linked_list.py`](core/linked_list.py) |
| **Team Selection Ranking** | Binary Max-Heap `PriorityQueue` (`-wins`) | $O(\log n)$ push, $O(n \log n)$ rank | [`core/priority_queue.py`](core/priority_queue.py) |
| **Participant Deletion** | Linear Search Filter (by ID or Name) | $O(n)$ | [`core/search.py`](core/search.py) |
| **Student & Roster PDFs** | ReportLab Tabular Document Builder | $O(n)$ | [`services/pdf_service.py`](services/pdf_service.py) |

---

## UI Preview

| Sports Events & Student Profile | Participation Registration |
| :---: | :---: |
| ![Sports Events and Student Profile](assets/ui_events_and_profile.jpg) | ![Participation Registration](assets/ui_registration.jpg) |

<div align="center">
  <b>Priority-Queue Team Selection &amp; Linear-Search Deletion</b><br/>
  <img src="assets/ui_team_selection_delete.jpg" alt="Team Selection and Delete UI" width="760"/>
</div>

---

## Quickstart

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the Application
```bash
python app.py
```
Open `http://127.0.0.1:5000` in your browser. Runtime CSV files and exported PDFs are stored cleanly inside `data/`.

### 3. Run the Test Suite
```bash
python -m unittest discover -s tests -v
```

---

## Supported Sports & Endpoints

| Sport | Auto-Selection Limit | Venue |
|---|---:|---|
| **Cricket** | 11 | Main Ground |
| **Football** | 11 | East Ground |
| **Volleyball** | 6 | Indoor Court |
| **Badminton** | 2 | Indoor Stadium |
| **Kabaddi** | 8 | Sports Arena |

<details>
<summary><b>API &amp; Route Reference</b></summary>

| Method & Route | Description |
|---|---|
| `GET /` | Main dashboard (events, student profiles, participation linked list, ranked queue) |
| `GET /event/<int:event_id>` | Detailed tournament schedule, instructions, and rules |
| `POST /add` | Add student profile to `students.csv` |
| `POST /add_participation` | Register student participation in `participation.csv` |
| `POST /delete_student` | Remove matching participation rows via linear search |
| `POST /add_team` | Push candidate into `PriorityQueue` ordered by wins |
| `GET /generate_team/<sport>` | Select top-$k$ players for `<sport>` from max-heap |
| `GET /download`, `/download_part`, `/download_team`, `/download_selected_team/<sport>` | Generate & download styled ReportLab PDF reports |
| `GET /clear`, `/clear_part`, `/clear_selected_team/<sport>` | Reset stored CSV records or cached sport selection |

</details>

---

## Repository Structure

```text
.
├── app.py                              # Application factory & Flask entrypoint
├── requirements.txt                    # Flask & ReportLab dependencies
├── .gitignore
├── assets/                             # Clean UI preview screenshots
├── docs/
│   └── ARCHITECTURE.md                 # Layer boundaries, diagrams & complexity notes
├── core/
│   ├── __init__.py
│   ├── linked_list.py                  # Singly LinkedList for participation records
│   ├── priority_queue.py               # Max-heap PriorityQueue for merit ranking
│   └── search.py                       # Linear search record filter
├── services/
│   ├── __init__.py
│   ├── events_catalog.py               # Event definitions & sport roster limits
│   ├── storage_service.py              # CSV persistence layer
│   ├── team_service.py                 # Heap-backed sport team selection
│   └── pdf_service.py                  # ReportLab PDF table exporter
├── web/
│   ├── __init__.py
│   ├── routes.py                       # Flask Blueprint controllers
│   ├── static/css/style.css            # Separated stylesheet
│   └── templates/                      # Jinja2 HTML views
│       ├── index.html
│       ├── event_details.html
│       └── selected_team.html
├── data/                               # Runtime CSV/PDF directory (gitignored)
└── tests/
    └── test_architecture.py            # Core DSA & Flask route test suite
```
