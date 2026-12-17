import hashlib
import json
from pathlib import Path


def calculate_sha256(file_path):
    content = Path(file_path).read_bytes()
    hash_value = hashlib.sha256(content).hexdigest()
    return hash_value


def create_baseline(file_path, baseline_path):
    hash_value = calculate_sha256(file_path)
    baseline = {file_path: hash_value}

    with Path(baseline_path).open("w", encoding="utf-8") as file:
        json.dump(baseline, file, indent=4)

    return "BASELINE_CREATED"


def check_integrity(file_path, baseline_path):
    try:
        with Path(baseline_path).open("r", encoding="utf-8") as file:
            baseline = json.load(file)
    except FileNotFoundError:
        return "BASELINE_MISSING"
    except json.JSONDecodeError:
        return "BASELINE_INVALID"

    if file_path not in baseline:
        return "BASELINE_MISSING"

    try:
        current_hash = calculate_sha256(file_path)
    except FileNotFoundError:
        return "FILE_MISSING"

    baseline_hash = baseline[file_path]

    if current_hash == baseline_hash:
        return "MATCH"
    else:
        return "CHANGED"