"""Search algorithms for record filtering and deletion."""


def linear_filter_records(
    records: list[list[str]],
    delete_id: str = "",
    delete_name: str = "",
) -> list[list[str]]:
    """
    Remove records matching delete_id or case-insensitive delete_name using O(n) linear search.

    If neither delete_id nor delete_name is provided, all records are retained.
    """
    target_id = delete_id.strip()
    target_name = delete_name.strip().lower()

    if not target_id and not target_name:
        return list(records)

    remaining = []
    for row in records:
        row_id = row[0].strip() if len(row) > 0 else ""
        row_name = row[1].strip().lower() if len(row) > 1 else ""

        if target_id and row_id == target_id:
            continue
        if target_name and row_name == target_name:
            continue
        remaining.append(row)

    return remaining
