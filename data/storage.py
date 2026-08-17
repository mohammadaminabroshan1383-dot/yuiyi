import json
from pathlib import Path


DATA_DIR = Path(__file__).parent
FILES = {
    "students": DATA_DIR / "students.json",
    "professors": DATA_DIR / "professors.json",
    "managers": DATA_DIR / "managers.json",
    "courses": DATA_DIR / "courses.json",
}


def _read_json(path: Path) -> list[dict]:
    if not path.exists() or not path.read_text(encoding="utf-8").strip():
        return []
    return json.loads(path.read_text(encoding="utf-8"))


def _write_json(path: Path, data: list[dict]):
    path.write_text(
        json.dumps(data, ensure_ascii=False, indent=4),
        encoding="utf-8",
    )


def load_all() -> dict[str, list[dict]]:
    return {name: _read_json(path) for name, path in FILES.items()}


def save_all(data: dict[str, list[dict]]):
    for name, path in FILES.items():
        _write_json(path, data[name])


def reset_storage():
    for path in FILES.values():
        _write_json(path, [])


for file_path in FILES.values():
    if not file_path.exists():
        _write_json(file_path, [])

