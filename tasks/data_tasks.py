"""
smart-autobot / tasks/data_tasks.py
Data automation utilities:
  - CSV processing and report generation
  - Batch file renaming
  - JSON ↔ CSV conversion
"""
import csv
import json
import os
from datetime import datetime
from pathlib import Path


def csv_to_report(csv_path: str, output_path: str = None) -> dict:
    """
    Read a CSV file and generate a summary report.
    Returns a dict with stats and saves a .txt report if output_path given.
    """
    path = Path(csv_path)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {csv_path}")

    rows = []
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        headers = reader.fieldnames or []
        for row in reader:
            rows.append(row)

    # Numeric column stats
    stats = {}
    for col in headers:
        values = []
        for row in rows:
            try:
                values.append(float(row[col].replace(",", ".")))
            except (ValueError, AttributeError):
                pass
        if values:
            stats[col] = {
                "min":  round(min(values), 2),
                "max":  round(max(values), 2),
                "avg":  round(sum(values) / len(values), 2),
                "sum":  round(sum(values), 2),
                "count": len(values)
            }

    report = {
        "file":       path.name,
        "rows":       len(rows),
        "columns":    headers,
        "generated":  datetime.now().isoformat(),
        "stats":      stats
    }

    if output_path:
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(f"REPORT — {path.name}\n")
            f.write(f"Generated: {report['generated']}\n")
            f.write(f"Total rows: {len(rows)}\n\n")
            for col, s in stats.items():
                f.write(f"[{col}]\n")
                for k, v in s.items():
                    f.write(f"  {k}: {v}\n")

    return report


def json_to_csv(json_path: str, csv_path: str) -> int:
    """Convert a JSON array file to CSV. Returns number of rows written."""
    with open(json_path, encoding="utf-8") as f:
        data = json.load(f)

    if not isinstance(data, list) or not data:
        raise ValueError("JSON must be a non-empty array of objects.")

    headers = list(data[0].keys())
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=headers)
        writer.writeheader()
        writer.writerows(data)
    return len(data)


def batch_rename(folder: str, prefix: str = "", suffix: str = "",
                 extension_filter: str = "") -> list[str]:
    """
    Batch rename files in a folder adding a prefix/suffix.
    Returns list of new filenames.
    """
    folder_path = Path(folder)
    renamed = []
    for i, file in enumerate(sorted(folder_path.iterdir()), start=1):
        if not file.is_file():
            continue
        if extension_filter and file.suffix.lower() != extension_filter.lower():
            continue
        new_name = f"{prefix}{i:03d}{suffix}{file.suffix}"
        new_path = folder_path / new_name
        file.rename(new_path)
        renamed.append(new_name)
    return renamed
