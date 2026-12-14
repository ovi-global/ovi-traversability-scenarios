"""Zero-dependency schema & scenario sanity validator for ovi-traversability-scenarios."""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SCHEMA_PATH = ROOT / "schemas" / "traversability-route-constraint.schema.json"
SCENARIOS_DIR = ROOT / "scenarios"


def main() -> int:
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    required_top = schema.get("required", [])
    print(f"[OK] Loaded JSON Schema: {schema.get('title')} (required keys: {len(required_top)})")

    yaml_files = sorted(SCENARIOS_DIR.glob("*.yaml"))
    if not yaml_files:
        print("[ERROR] No scenario YAML files found.", file=sys.stderr)
        return 1

    for yf in yaml_files:
        text = yf.read_text(encoding="utf-8")
        missing = [k for k in required_top if f"{k}:" not in text]
        if missing:
            print(f"[FAIL] {yf.name} missing required top-level keys: {missing}", file=sys.stderr)
            return 1
        if "elevator_retrofit_required: false" not in text:
            print(f"[FAIL] {yf.name} must declare elevator_retrofit_required: false", file=sys.stderr)
            return 1
        print(f"[OK] Validated scenario: {yf.name}")

    print("[PASS] All schemas and scenarios verified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
