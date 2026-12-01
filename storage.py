import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
RECEIPTS_FILE = DATA_DIR / "receipts.json"


def initialize_storage():
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    if not RECEIPTS_FILE.exists():
        save_receipts([])


def load_receipts():
    initialize_storage()

    try:
        with RECEIPTS_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, list):
            raise ValueError("Receipt data must be a list.")

        return data

    except (json.JSONDecodeError, OSError, ValueError):
        print("Warning: Receipt file is invalid. Starting with empty records.")
        return []


def save_receipts(receipts):
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    temporary_file = RECEIPTS_FILE.with_suffix(".tmp")

    with temporary_file.open("w", encoding="utf-8") as file:
        json.dump(receipts, file, indent=4)

    temporary_file.replace(RECEIPTS_FILE)
