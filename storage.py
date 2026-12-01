import json
from pathlib import Path
from typing import Any
class StorageError(Exception):
    """Custom exception for file persistence issues."""
def load_expenses(file_path: Path) -> list[dict[str, Any]]:
    if not file_path.exists():
        return []
    try:
        content = file_path.read_text(encoding="utf-8").strip()
        if not content:
            return []
        data = json.loads(content)
        if not isinstance(data, list):
            raise StorageError("Corrupted data format: expected a list.")
        return data
    except (OSError, json.JSONDecodeError) as exc:
        raise StorageError(f"Failed to load expenses from {file_path}: {exc}") from exc
def save_expenses(file_path: Path, expenses: list[dict[str, Any]]) -> None:
    try:
        file_path.write_text(
            json.dumps(expenses, indent=2) + "\n",
            encoding="utf-8",
        )
    except OSError as exc:
        raise StorageError(f"Failed to save expenses to {file_path}: {exc}") from exc