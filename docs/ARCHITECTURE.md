# System Architecture

This project follows a **4-layer separated architecture** that isolates pure Data Structures & Algorithms (`core/`), domain services & persistence (`services/`), HTTP routing & UI rendering (`web/`), and verification (`tests/`).

---

## Layer Diagram

```mermaid
flowchart TB
    subgraph Presentation["Presentation Layer (web/)"]
        R["web/routes.py<br/>Flask Blueprint"]
        T["web/templates/<br/>Jinja2 Views"]
        S["web/static/css/style.css<br/>Stylesheet"]
        R --> T
        T --> S
    end

    subgraph Services["Service & Persistence Layer (services/)"]
        EC["events_catalog.py<br/>Event Rules & Roster Limits"]
        SS["storage_service.py<br/>CSV Repository"]
        TS["team_service.py<br/>Merit Team Generator"]
        PS["pdf_service.py<br/>ReportLab Table Builder"]
    end

    subgraph Core["Core DSA Layer (core/)"]
        LL["linked_list.py<br/>Node & LinkedList"]
        PQ["priority_queue.py<br/>Max-Heap PriorityQueue"]
        LS["search.py<br/>Linear Search Filter"]
    end

    subgraph Storage["Runtime Storage (data/)"]
        CSV1[("students.csv")]
        CSV2[("participation.csv")]
        PDF[("Generated PDF Reports")]
    end

    R --> EC
    R --> SS
    R --> TS
    R --> PS
    SS --> LL
    SS --> LS
    SS --> CSV1
    SS --> CSV2
    TS --> PQ
    PS --> PDF
```

---

## Responsibility Matrix

| Layer | Package | Responsibilities | Dependencies |
|---|---|---|---|
| **Core DSA** | [`core/`](../core/) | Implements `LinkedList`, `PriorityQueue` (`heapq` max-heap), and `linear_filter_records` | Python stdlib only (`heapq`) |
| **Services** | [`services/`](../services/) | Manages CSV I/O, sport event catalog, team selection limits, and ReportLab PDF generation | `core/`, `reportlab` |
| **Presentation** | [`web/`](../web/) | Handles HTTP endpoints, form submissions, Jinja2 rendering, and static CSS | `services/`, `flask` |
| **Bootstrap** | [`app.py`](../app.py) | Application factory (`create_app`) wiring `StorageService`, `TeamService`, and `Blueprint` | `services/`, `web/` |
| **Verification** | [`tests/`](../tests/) | Unit tests for DSA invariants and end-to-end Flask route + PDF checks | `unittest` |

---

## Request Lifecycle (Team Selection & Export)

```mermaid
sequenceDiagram
    actor Admin
    participant Web as web/routes.py
    participant TeamSvc as services/team_service.py
    participant Heap as core/priority_queue.py
    participant PDF as services/pdf_service.py

    Admin->>Web: POST /add_team (id, name, sport, wins)
    Web->>TeamSvc: add_candidate(...)
    TeamSvc->>Heap: heappush((-wins, id, name, sport))
    Web-->>Admin: 302 Redirect /

    Admin->>Web: GET /generate_team/Cricket
    Web->>TeamSvc: generate_team("Cricket")
    TeamSvc->>Heap: get_sorted()
    TeamSvc-->>Web: Top 11 Cricket players
    Web-->>Admin: Render selected_team.html

    Admin->>Web: GET /download_selected_team/Cricket
    Web->>PDF: build_table_pdf(...)
    PDF-->>Admin: Cricket_team.pdf
```

---

## Algorithmic Complexity

| Operation | Underlying Data Structure / Algorithm | Time Complexity | Space Complexity |
|---|---|---:|---:|
| Add student / participation record | CSV append | $O(1)$ | $O(1)$ |
| Traverse participation list | Singly `LinkedList` (`append` + `to_list`) | $O(n)$ per append, $O(n)$ traverse | $O(n)$ |
| Delete participant by ID or name | Linear search filter (`linear_filter_records`) | $O(n)$ | $O(n)$ |
| Enqueue team candidate | Binary max-heap (`heapq.heappush` on `-wins`) | $O(\log n)$ | $O(n)$ |
| Rank & select top $k$ sport roster | Heap sort / filtered scan (`get_sorted`) | $O(n \log n)$ | $O(n)$ |
| Generate PDF table report | ReportLab `Table` builder | $O(n)$ | $O(n)$ |
