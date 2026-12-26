"""Locate retention drops in a video timeline."""
import csv
import io
import math


def analyze(text):
    drops = []
    previous = None
    count = 0
    for row in csv.DictReader(io.StringIO(text)):
        count += 1
        t, value = float(row["second"]), float(row["retention"])
        if not all(math.isfinite(x) and x >= 0 for x in (t, value)):
            raise ValueError("Expected finite nonnegative values")
        if previous:
            start, before = previous
            if t <= start:
                raise ValueError("Seconds must increase")
            if before > value:
                drops.append(dict(start=start, end=t, loss_pp=round(before - value, 4)))
        previous = t, value
    if count < 2:
        raise ValueError("Provide at least two samples")
    return sorted(drops, key=lambda d: -d["loss_pp"])[:5]

    
if __name__ == "__main__":
    import argparse
    import json
    from pathlib import Path

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, help="UTF-8 input")
    args = parser.parse_args()
    try:
        report = analyze(args.file.read_text(encoding="utf-8-sig"))
        print(json.dumps(report, indent=2, ensure_ascii=False, allow_nan=False))
    except (ValueError, OSError, ArithmeticError, KeyError, TypeError) as error:
        parser.error(str(error))
