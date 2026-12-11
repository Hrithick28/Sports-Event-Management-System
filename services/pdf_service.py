"""ReportLab PDF table export utilities."""

from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle


def build_table_pdf(
    output_path: str,
    headers: list[str],
    rows: list[list],
    header_color=colors.red,
    center_align: bool = False,
) -> str:
    """Render a styled tabular PDF document and return its output path."""
    table_data = [headers] + list(rows)
    pdf = SimpleDocTemplate(output_path, pagesize=letter)
    table = Table(table_data)

    style_rules = [
        ("BACKGROUND", (0, 0), (-1, 0), header_color),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 1, colors.black),
    ]
    if center_align:
        style_rules.append(("ALIGN", (0, 0), (-1, -1), "CENTER"))

    table.setStyle(TableStyle(style_rules))
    pdf.build([table])
    return output_path
