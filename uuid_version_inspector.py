"""Inspect UUID structure and version metadata."""
from __future__ import annotations
import argparse
import json
import sys
import uuid
from pathlib import Path

def inspect(value: str) -> dict[str, object]:
    parsed = uuid.UUID(value)
    version = parsed.version
    info: dict[str, object] = {"input": value, "canonical": str(parsed), "hex": parsed.hex, "variant": parsed.variant, "version": version, "isNil": parsed.int == 0}
    if version == 1:
        info["time"] = parsed.time
        info["clockSequence"] = parsed.clock_seq
        info["node"] = f"{parsed.node:012x}"
    elif version == 6:
        info["time"] = parsed.time
        info["clockSequence"] = parsed.clock_seq
        info["node"] = f"{parsed.node:012x}"
    elif version == 7:
        info["unixMilliseconds"] = parsed.int >> 80
    return info

def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Inspect UUID version and variant metadata.")
    parser.add_argument("values", nargs="+", help="UUID strings")
    args = parser.parse_args(argv)
    reports = []
    invalid = False
    for value in args.values:
        try:
            reports.append(inspect(value))
        except (ValueError, AttributeError) as exc:
            invalid = True
            reports.append({"input": value, "error": str(exc)})
    print(json.dumps(reports[0] if len(reports) == 1 else reports, indent=2))
    return 1 if invalid else 0

if __name__ == "__main__": raise SystemExit(main())
