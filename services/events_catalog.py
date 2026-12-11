"""Static catalog of campus sports events and roster size limits."""

TEAM_LIMITS: dict[str, int] = {
    "Cricket": 11,
    "Football": 11,
    "Volleyball": 6,
    "Badminton": 2,
    "Kabaddi": 8,
}

SPORTS_EVENTS: list[dict] = [
    {
        "id": 0,
        "name": "Cricket",
        "date": "15 March 2026",
        "time": "9:00 AM",
        "venue": "Main Ground",
        "instructions": "Bring college ID card, wear proper sports dress, and report 30 minutes early.",
        "rules": [
            "Each team must have 11 players.",
            "Match will be played for 10 overs per side.",
            "Umpire's decision will be final.",
            "Late entry is not allowed.",
            "Contact the Campus Cricket Coordinator at the Sports Desk for match-day queries.",
        ],
    },
    {
        "id": 1,
        "name": "Football",
        "date": "16 March 2026",
        "time": "8:30 AM",
        "venue": "East Ground",
        "instructions": "Wear football shoes, bring ID card, and come 20 minutes before match time.",
        "rules": [
            "Each team must have 7 players.",
            "Match duration is 20 minutes per half.",
            "Rough play will lead to disqualification.",
            "All players must follow referee instructions.",
            "Contact the Campus Football Coordinator at the Sports Desk for match-day queries.",
        ],
    },
    {
        "id": 2,
        "name": "Volleyball",
        "date": "17 March 2026",
        "time": "10:00 AM",
        "venue": "Indoor Court",
        "instructions": "Participants should report before 9:30 AM in proper sports uniform.",
        "rules": [
            "Each team must have 6 players.",
            "Match will be best of 3 sets.",
            "Rotation rule must be followed.",
            "Net touch is considered a fault.",
            "Contact the Campus Volleyball Coordinator at the Sports Desk for match-day queries.",
        ],
    },
    {
        "id": 3,
        "name": "Badminton",
        "date": "18 March 2026",
        "time": "11:00 AM",
        "venue": "Indoor Stadium",
        "instructions": "Bring your racket, shuttle will be provided, and reach 15 minutes early.",
        "rules": [
            "Singles knockout format.",
            "Standard badminton scoring system will be used.",
            "Players must be ready at the scheduled time.",
            "Any misconduct leads to elimination.",
            "Contact the Campus Badminton Coordinator at the Sports Desk for match-day queries.",
        ],
    },
    {
        "id": 4,
        "name": "Kabaddi",
        "date": "19 March 2026",
        "time": "2:00 PM",
        "venue": "Sports Arena",
        "instructions": "Wear sports dress, trim nails, and report 30 minutes before the match.",
        "rules": [
            "Each team must have 7 players.",
            "Bonus and raid points will be counted officially.",
            "Unsafe tackling is not allowed.",
            "Referee decision will be final.",
            "Contact the Campus Kabaddi Coordinator at the Sports Desk for match-day queries.",
        ],
    },
]


def get_event_by_id(event_id: int) -> dict | None:
    """Return an event dictionary matching event_id, or None if not found."""
    for event in SPORTS_EVENTS:
        if event["id"] == event_id:
            return event
    return None
