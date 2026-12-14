"""Check that the figures quoted in REPORT.md appear in the runner's own per-run READMEs. Standard library only.
Usage: python check_report.py <folder with the <id>-README.md files>"""
import pathlib
import sys

EXPECTED = {
    "0885c26e": ["119.2 (113.7-124.3)", "1498.9 (1469.3-1565.1)", "112.7 (110.2-125.1)", "1548.7 (1525.8-1599.9)", "105.1 (102.9-110.5)"],
    "9657aac5": ["118.5 (113.3-124.7)", "1499.6 (1461.7-1558.4)", "112.0 (109.3-124.6)", "1548.7 (1531.8-1594.1)", "104.7 (102.8-110.4)"],
    "3de104fd": ["111.6 (103.3-116.0)", "1390.2 (1376.6-1478.1)", "103.9 (101.6-122.7)", "1487.9 (1455.9-1508.6)", "99.8 (92.7-104.1)"],
    "f5fbbd50": ["117.9 (110.6-120.3)", "1432.2 (1400.6-1496.6)", "113.9 (110.1-124.8)", "1544.8 (1522.1-1582.5)", "105.3 (103.7-109.9)"],
}
ALWAYS = ["Status: complete", "Sanity checks: **10 of 12**", "UD-Q6_K_XL", "Context 262144"]

folder = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
report = (folder / "REPORT.md").read_text(encoding="utf-8")
bad = 0
for run, values in EXPECTED.items():
    text = (folder / f"{run}-README.md").read_text(encoding="utf-8")
    for value in values + ALWAYS:
        if value not in text:
            print(f"MISSING in {run}-README.md: {value}")
            bad += 1
    for value in values:
        if value not in report:
            print(f"MISSING in REPORT.md: {value}")
            bad += 1
    for name in ("config.json", "results.json", "outputs.jsonl"):
        if not (folder / f"{run}-{name}").is_file():
            print(f"MISSING file: {run}-{name}")
            bad += 1
print("CHECK FAILED" if bad else "CHECK OK: 4 runs, every quoted figure found in the runner's reports")
sys.exit(1 if bad else 0)
