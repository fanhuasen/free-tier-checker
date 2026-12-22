#!/usr/bin/env python3
"""Query the free-tier-checker dataset."""
import argparse, json, pathlib, sys

DATA = pathlib.Path(__file__).resolve().parent.parent / "data" / "services.json"

def load():
    return json.loads(DATA.read_text(encoding="utf-8"))

def show(rows):
    for r in rows:
        print(f"[{r['verdict']}] {r['name']} ({r['category']}, checked {r['checked']})")
        print(f"  free: {r['free_tier']}")
        print(f"  card: {r['card_required']} | network: {r['network']}")
        print(f"  terms: {r['terms_note']}")
        print(f"  source: {r['source']}")
    print(f"\n{len(rows)} record(s)")

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--list", action="store_true", help="list all records")
    p.add_argument("--no-card", action="store_true", help="only records that need no card")
    p.add_argument("--verdict", choices=["usable", "limited", "record-only", "dead"])
    p.add_argument("--search", metavar="TEXT", help="search by name")
    a = p.parse_args()
    rows = load()
    if a.no_card:
        rows = [r for r in rows if r["card_required"].startswith("no") or r["card_required"].startswith("usually no")]
    if a.verdict:
        rows = [r for r in rows if r["verdict"] == a.verdict]
    if a.search:
        rows = [r for r in rows if a.search.lower() in r["name"].lower()]
    if not (a.list or a.no_card or a.verdict or a.search):
        p.print_help(); return 1
    show(rows)
    return 0

if __name__ == "__main__":
    sys.exit(main())
