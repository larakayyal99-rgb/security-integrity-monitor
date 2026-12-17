import hashlib
import json
from pathlib import Path


def calculate_sha256(file_path):
    content = Path(file_path).read_bytes()
    return hashlib.sha256(content).hexdigest()


def create_baseline(file_path, baseline_path):
    try:
        hash_value = calculate_sha256(file_path)
    except FileNotFoundError:
        return "FILE_MISSING"
    except OSError:
        return "FILE_READ_ERROR"

    baseline = {str(file_path): hash_value}

    try:
        with Path(baseline_path).open("w", encoding="utf-8") as file:
            json.dump(baseline, file, indent=4)
    except OSError:
        return "BASELINE_WRITE_ERROR"

    return "BASELINE_CREATED"


def check_integrity(file_path, baseline_path):
    try:
        with Path(baseline_path).open("r", encoding="utf-8") as file:
            baseline = json.load(file)
    except FileNotFoundError:
        return "BASELINE_MISSING"
    except (json.JSONDecodeError, UnicodeDecodeError):
        return "BASELINE_INVALID"
    except OSError:
        return "BASELINE_READ_ERROR"

    if not isinstance(baseline, dict):
        return "BASELINE_INVALID"

    file_key = str(file_path)

    if file_key not in baseline:
        return "BASELINE_MISSING"

    baseline_hash = baseline[file_key]

    if not isinstance(baseline_hash, str):
        return "BASELINE_INVALID"

    if len(baseline_hash) != 64:
        return "BASELINE_INVALID"

    if any(character not in "0123456789abcdef" for character in baseline_hash):
        return "BASELINE_INVALID"

    try:
        current_hash = calculate_sha256(file_path)
    except FileNotFoundError:
        return "FILE_MISSING"
    except OSError:
        return "FILE_READ_ERROR"

    if current_hash == baseline_hash:
        return "MATCH"

    return "CHANGED"