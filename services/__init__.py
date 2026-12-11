"""Service layer encapsulating catalog data, CSV persistence, team selection, and PDF export."""

from .events_catalog import SPORTS_EVENTS, TEAM_LIMITS, get_event_by_id
from .pdf_service import build_table_pdf
from .storage_service import StorageService
from .team_service import TeamService

__all__ = [
    "SPORTS_EVENTS",
    "TEAM_LIMITS",
    "get_event_by_id",
    "build_table_pdf",
    "StorageService",
    "TeamService",
]
