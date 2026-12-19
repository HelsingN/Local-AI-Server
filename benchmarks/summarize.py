"""Summarize complete cold/warm pairs from successful runs."""
import csv
import math
import sys
from collections import defaultdict
from pathlib import Path
from statistics import median

FIELDS = Path(__file__).with_name("template.csv").read_text().strip().split(",")


def summarize(stream):
    reader = csv.DictReader(stream)
    if reader.fieldnames != FIELDS:
        raise ValueError("Expected the exact template header")
    groups = defaultdict(dict)
    for line, row in enumerate(reader, 2):
        if None in row or not all(v and v.strip() for v in row.values()):
            raise ValueError(f"Invalid row {line}")
        config, drive, phase, pair = (row[k].strip() for k in FIELDS[:4])
        if phase not in ("cold", "warm") or drive not in ("nvme", "t9"):
            raise ValueError(f"Invalid drive or phase on line {line}")
        values = [float(row[k]) for k in FIELDS[4:]]
        if any(not math.isfinite(v) or v < 0 for v in values) or min(values[2:5]) <= 0:
            raise ValueError(f"Invalid measurement on line {line}")
        group = groups[config, drive, phase]
        if pair in group:
            raise ValueError(f"Duplicate run on line {line}")
        group[pair] = values
    if not groups:
        raise ValueError("No measurements")
    output = []
    for (config, drive, phase), pairs in sorted(groups.items()):
        other = "warm" if phase == "cold" else "cold"
        if len(pairs) < 3 or pairs.keys() != groups.get((config, drive, other), {}).keys():
            raise ValueError(f"{config}/{drive} needs at least three matched pairs")
        metrics = list(zip(*pairs.values()))
        output.append([config, drive, phase, len(pairs), *map(median, metrics),
                       min(metrics[3]), max(metrics[3])])
    return output


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 benchmarks/summarize.py FILE.csv")
    try:
        with open(sys.argv[1], encoding="utf-8-sig", newline="") as source:
            rows = summarize(source)
    except (ValueError, OSError, csv.Error) as error:
        sys.exit(str(error))
    writer = csv.writer(sys.stdout)
    writer.writerow([*FIELDS[:3], "n", *FIELDS[4:], "gen_min", "gen_max"])
    writer.writerows(rows)
