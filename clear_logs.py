"""
clear_logs.py
Clears all mock log files from the 'logs/', 'SUCCESSFUL/', and 'BAD/' directories.
Optionally removes the directories themselves if empty.
"""

import os
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DIRS_TO_CLEAR = [
    os.path.join(BASE_DIR, "logs"),
    os.path.join(BASE_DIR, "SUCCESSFUL"),
    os.path.join(BASE_DIR, "BAD"),
]


def clear_directory(dir_path):
    """Clear all files from a directory and remove it if empty."""
    dir_name = os.path.basename(dir_path)

    if not os.path.exists(dir_path):
        print(f"  Skipping '{dir_name}/' — does not exist.")
        return 0

    files = [f for f in os.listdir(dir_path) if os.path.isfile(os.path.join(dir_path, f))]

    if not files:
        print(f"  '{dir_name}/' is already empty.")
        os.rmdir(dir_path)
        print(f"  '{dir_name}/' directory removed.")
        return 0

    removed = 0
    for filename in files:
        filepath = os.path.join(dir_path, filename)
        try:
            os.remove(filepath)
            print(f"    ✗ Removed: {dir_name}/{filename}")
            removed += 1
        except OSError as e:
            print(f"    ⚠ Failed to remove {dir_name}/{filename}: {e}")

    # Remove the directory if it's now empty
    remaining = os.listdir(dir_path)
    if not remaining:
        os.rmdir(dir_path)
        print(f"  '{dir_name}/' directory removed (empty).")

    return removed


def main():
    total_removed = 0

    print("Clearing log files...\n")
    for dir_path in DIRS_TO_CLEAR:
        total_removed += clear_directory(dir_path)

    print(f"\nDone! {total_removed} file(s) removed total.")


if __name__ == "__main__":
    main()
