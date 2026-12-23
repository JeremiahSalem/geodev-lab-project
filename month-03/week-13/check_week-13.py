"""Check the Week 13 deliverables.

Run from the repository root:
    uv run month-03/week-13/check_week13.py
"""
import csv
import os
import re
import subprocess
import sys
from pathlib import Path

WEEK = Path("month-03/week-13")
WEEK_GIT = "month-03/week-13"
SUGGESTED_COMMIT = "Week 13: batch processing with error handling and logs"
REQUIRED = [
    "paths_demo.py",
    "batch_convert.py",
    "batch_summary.csv",
    "batch_run.log",
    "my_batch.py",
    "my_batch_summary.csv",
    "my_batch_run.log",
    "README.md",
]
KNOWN_TYPOS = {
    "streamHandler": "use logging.StreamHandler",
    '"logitude"': 'misspelt "longitude"',
    'glob("*csv")': 'use glob("*.csv")',
    '"_main_"': 'use "__main__" with double underscores',
    "pyrogio": 'the library is called "pyogrio"',
    "data/processes": 'the folder is "data/processed"',
    "%.if": 'use "%.1f"',
}
MAIN_GUARD = r"""if\s+__name__\s*==\s*["']__main__["']"""
PLACEHOLDER = r"\[(?:paste|one line|fill in|describe|what)[^\]]*\]"

counts = {"PASS": 0, "WARN": 0, "FAIL": 0}


def report(status, label, detail=""):
    counts[status] += 1
    print(f"[{status}] {label}")
    if detail:
        print(f"       -> {detail}")


def read(path):
    return Path(path).read_text(encoding="utf-8", errors="replace")


def has(text, pattern):
    return re.search(pattern, text) is not None


def git(*args):
    """Return the output lines, or None if git is missing or the command fails."""
    try:
        done = subprocess.run(["git", *args], capture_output=True, text=True)
    except FileNotFoundError:
        return None
    if done.returncode != 0:
        return None
    return done.stdout.strip().splitlines()


def summary_rows(path):
    with open(path, newline="", encoding="utf-8", errors="replace") as f:
        return list(csv.DictReader(f))


# ---------- 1. folder and files ----------
def check_files():
    print("\n1. Folder and files")
    if not WEEK.exists():
        old = [p for p in ("Month03/week13", "Month03/Week13", "Month_3/Week_13") if Path(p).exists()]
        detail = f"found {old[0]} instead: rename it to month-03/week-13" if old else \
            "folder not found. Run this script from the repository root"
        report("FAIL", "folder month-03/week-13 exists", detail)
        return False
    report("PASS", "folder month-03/week-13 exists")
    for name in REQUIRED:
        path = WEEK / name
        if not path.exists():
            report("FAIL", f"{name} exists", "file not found")
        elif path.stat().st_size == 0:
            report("FAIL", f"{name} has content", "the file is empty (a log stays empty if main() never ran)")
        else:
            report("PASS", f"{name} exists and has content")
    return True


# ---------- 2. scripts ----------
def check_scripts():
    print("\n2. Scripts")
    for name in ("paths_demo.py", "batch_convert.py", "my_batch.py"):
        path = WEEK / name
        if not path.exists():
            continue
        text = read(path)
        try:
            compile(text, name, "exec")
        except SyntaxError as error:
            report("FAIL", f"{name} has no syntax errors", f"line {error.lineno}: {error.msg}")
            continue
        report("PASS", f"{name} has no syntax errors")

        found = [f"{bad} ({fix})" for bad, fix in KNOWN_TYPOS.items() if bad in text]
        if found:
            report("FAIL", f"{name} has none of the known typos", "; ".join(found))
        else:
            report("PASS", f"{name} has none of the known typos")

        if name == "paths_demo.py":
            if "Path(" in text:
                report("PASS", "paths_demo.py uses pathlib Path")
            else:
                report("FAIL", "paths_demo.py uses pathlib Path", "it needs Path(...) with a capital P")
            continue

        if has(text, MAIN_GUARD):
            report("PASS", f"{name} calls main() under the __main__ guard")
        else:
            report("FAIL", f"{name} calls main() under the __main__ guard",
                   'the last lines must be: if __name__ == "__main__": main()')
        if has(text, r"\btry\s*:") and has(text, r"\bexcept\b"):
            report("PASS", f"{name} handles errors with try/except")
        else:
            report("FAIL", f"{name} handles errors with try/except")
        if "FileHandler" in text:
            report("PASS", f"{name} writes a log file")
        else:
            report("FAIL", f"{name} writes a log file", "add logging.FileHandler(LOG_FILE) to the handlers")

    guided = WEEK / "batch_convert.py"
    if guided.exists():
        text = read(guided)
        if has(text, r"\.rename\(\s*columns=") and "lat" in text:
            report("PASS", "batch_convert.py has the Egbeda fix (the rename line)")
        else:
            report("FAIL", "batch_convert.py has the Egbeda fix",
                   'inside csv_to_points add: table = table.rename(columns={"lat": "latitude", "lon": "longitude", "facility": "name"})')

    mine = WEEK / "my_batch.py"
    if mine.exists():
        if "EDO_BOX" in read(mine):
            report("PASS", "my_batch.py has the upgraded coordinate checks")
        else:
            report("WARN", "my_batch.py has the upgraded coordinate checks",
                   "no EDO_BOX found: you still have the first version, so a point outside Edo State will not fail")


# ---------- 3. outputs and logs ----------
def check_outputs():
    print("\n3. Outputs and logs")

    path = WEEK / "batch_summary.csv"
    if path.exists() and path.stat().st_size:
        rows = summary_rows(path)
        statuses = [r.get("status", "") for r in rows]
        if not rows:
            report("FAIL", "batch_summary.csv has rows", "the run found no CSV files")
        else:
            report("PASS", f"batch_summary.csv has {len(rows)} rows")
            if set(statuses) == {"skipped"}:
                report("WARN", "batch_summary.csv records a conversion",
                       "every row says skipped (a second run). Delete data/processed/lga_points/*.gpkg and rerun to record a fresh run")
            failed = [r.get("file", "?") for r in rows if r.get("status") == "failed"]
            if failed:
                report("WARN", "the guided run converted every file", "failed: " + ", ".join(failed))
            egbeda = [r for r in rows if "egbeda" in r.get("file", "").lower()]
            if not egbeda:
                report("WARN", "the summary has an Egbeda row", "check that the Egbeda CSV is in data/raw/lga_facilities")
            elif all(r.get("status") in ("done", "skipped") for r in egbeda):
                report("PASS", "the Egbeda file converted")
            else:
                report("FAIL", "the Egbeda file converted", "it failed: check the rename line in csv_to_points")

    path = WEEK / "batch_run.log"
    if path.exists() and path.stat().st_size:
        if "Finished" in read(path):
            report("PASS", "batch_run.log shows a completed run")
        else:
            report("FAIL", "batch_run.log shows a completed run",
                   "no 'Finished' line: the run never completed. Check the __main__ guard")

    path = WEEK / "my_batch_summary.csv"
    if path.exists() and path.stat().st_size:
        rows = summary_rows(path)
        statuses = [r.get("status", "") for r in rows]
        if "failed" in statuses:
            report("PASS", f"my_batch_summary.csv shows {statuses.count('failed')} deliberate failure(s)")
        else:
            report("FAIL", "my_batch_summary.csv shows at least one deliberate failure",
                   "put a bad CSV in data/processed/my_lga_csv and rerun my_batch.py")
        if "done" in statuses:
            report("PASS", "my_batch_summary.csv shows converted files")
        else:
            report("WARN", "my_batch_summary.csv shows converted files", "no row says done (all skipped?)")
        if rows and "message" not in rows[0]:
            report("WARN", "my_batch_summary.csv has a message column", "the upgraded my_batch.py writes the reason for each failure")

    path = WEEK / "my_batch_run.log"
    if path.exists() and path.stat().st_size:
        text = read(path)
        errors = [l for l in text.splitlines() if " ERROR " in l and "failed on" in l]
        if errors:
            report("PASS", f"my_batch_run.log records {len(errors)} failure line(s)")
            print("       log lines you can paste into the README:")
            for line in errors[-2:]:
                print("         " + line[:160])
        else:
            report("FAIL", "my_batch_run.log records a failure", "no 'ERROR ... failed on' line found")
        if "Finished" in text:
            report("PASS", "my_batch_run.log shows a completed run")
        else:
            report("FAIL", "my_batch_run.log shows a completed run", "no 'Finished' line")


# ---------- 4. READMEs ----------
def check_readmes():
    print("\n4. READMEs")
    week = WEEK / "README.md"
    if week.exists():
        text = read(week)
        if len(text) < 400:
            report("WARN", "week README is more than a few lines", f"only {len(text)} characters")
        if has(text, r"(?i)what (broke|went wrong)"):
            report("PASS", "week README has a 'what broke' section")
        else:
            report("FAIL", "week README has a 'what broke' section", "add a heading such as: What broke and what the log said")
        if has(text, r"ERROR|failed on"):
            report("PASS", "week README quotes what the log said")
        else:
            report("FAIL", "week README quotes what the log said", "paste your failure log lines under that heading")
        missing = [s for s in ("paths_demo.py", "batch_convert.py", "my_batch.py") if s not in text]
        if missing:
            report("WARN", "week README mentions every script", "missing: " + ", ".join(missing))
        left = re.findall(PLACEHOLDER, text, flags=re.I)
        if left:
            report("FAIL", "week README has no leftover placeholders", "still contains: " + "; ".join(left[:4]))
        else:
            report("PASS", "week README has no leftover placeholders")

    root = Path("README.md")
    if not root.exists():
        report("FAIL", "main README.md exists", "not found in the repository root")
        return
    text = read(root)
    if has(text, r"(?i)week\s*13") and "my_batch.py" in text and has(text, r"(?i)\blog"):
        report("PASS", "main README has the Week 13 line (my_batch.py and logs)")
    else:
        report("FAIL", "main README has the Week 13 line",
               "add: - Week 13: Batch processing. my_batch.py converts [what] for every file in a folder and logs each run.")
    if has(text, r"\[what\]"):
        report("FAIL", "main README has no [what] placeholder", "replace [what] with what my_batch.py processes")


# ---------- 5. git and GitHub ----------
def check_git():
    print("\n5. Git and GitHub")
    inside = git("rev-parse", "--is-inside-work-tree")
    if not inside:
        report("FAIL", "this is a git repository", "run this script from the repository root, and check that git is installed")
        return

    committed = set(git("ls-tree", "-r", "--name-only", "HEAD") or [])
    tracked = set(git("ls-files") or []) | committed

    for name in REQUIRED:
        full = f"{WEEK_GIT}/{name}"
        if full in committed:
            report("PASS", f"{name} is committed")
        elif full in tracked:
            report("FAIL", f"{name} is committed", "it is staged but not committed yet")
        else:
            report("FAIL", f"{name} is committed", "not in the repository: run git add on it")

    gpkg = sorted(p for p in tracked
                  if p.startswith(("data/processed/lga_points/", "data/processed/my_lga_points/"))
                  and p.lower().endswith(".gpkg"))
    if gpkg:
        report("FAIL", "no converted GeoPackages are committed",
               f"{len(gpkg)} tracked, for example {gpkg[0]}. Remove with: git rm --cached -r data/processed/lga_points data/processed/my_lga_points")
    else:
        report("PASS", "no converted GeoPackages are committed")

    rasters = sorted(p for p in tracked if p.lower().endswith((".tif", ".tiff")))
    if rasters:
        report("FAIL", "no raster is committed", f"tracked: {', '.join(rasters[:3])}. Remove with: git rm --cached <file>")
    else:
        report("PASS", "no raster is committed")

    too_big = [(p, os.path.getsize(p) / 1024 / 1024) for p in sorted(tracked)
               if os.path.isfile(p) and os.path.getsize(p) > 50 * 1024 * 1024]
    if any(size > 100 for _, size in too_big):
        report("FAIL", "no tracked file is over GitHub's 100 MB limit",
               ", ".join(f"{p} ({size:.0f} MB)" for p, size in too_big))
    elif too_big:
        report("WARN", "no tracked file is over 50 MB", ", ".join(f"{p} ({size:.0f} MB)" for p, size in too_big))
    else:
        report("PASS", "no tracked file is over 50 MB")

    ignore = read(".gitignore") if Path(".gitignore").exists() else ""
    for pattern in ("data/processed/lga_points/", "*.tif"):
        if pattern in ignore:
            report("PASS", f".gitignore contains {pattern}")
        else:
            report("FAIL", f".gitignore contains {pattern}", "add it to .gitignore")

    dirty = git("status", "--porcelain", "--", WEEK_GIT, "README.md", ".gitignore") or []
    if dirty:
        report("WARN", "no uncommitted changes in week 13, README.md or .gitignore", f"{len(dirty)} pending, for example: {dirty[0]}")
    else:
        report("PASS", "no uncommitted changes in week 13, README.md or .gitignore")

    subjects = [s.strip().lower() for s in (git("log", "--pretty=%s", "-n", "50") or [])]
    if SUGGESTED_COMMIT.lower() in subjects:
        report("PASS", "the suggested commit message was used")
    else:
        report("WARN", "the suggested commit message was used", f'commit with: "{SUGGESTED_COMMIT}"')

    upstream = git("rev-parse", "--abbrev-ref", "--symbolic-full-name", "@{u}")
    if not upstream:
        report("WARN", "the branch tracks a GitHub branch", "run: git push -u origin main")
    else:
        ahead = git("rev-list", "--count", "@{u}..HEAD")
        n = int(ahead[0]) if ahead else 0
        if n:
            report("FAIL", "all commits are pushed", f"{n} commit(s) not pushed yet: run git push")
        else:
            report("PASS", "all commits are pushed (as of your last push or fetch)")
        remote_files = set(git("ls-tree", "-r", "--name-only", upstream[0]) or [])
        missing = [n for n in REQUIRED if f"{WEEK_GIT}/{n}" not in remote_files]
        if missing:
            report("FAIL", "every required file is on GitHub", "missing there: " + ", ".join(missing))
        else:
            report("PASS", "every required file is on GitHub")


# ---------- 6. things only you can do ----------
def manual_items():
    print("\n6. Do these by hand")
    url = (git("remote", "get-url", "origin") or ["<run: git remote get-url origin>"])[0]
    print(f"[TODO] Open {url} in a private window, to confirm the repository is public")
    print("[TODO] Submit that link on Google Classroom (Week 13 Task under Month 03) and click Turn in")
    print("[TODO] Take the Week 13 quiz (one attempt, the last quiz of the month)")


def main():
    if check_files():
        check_scripts()
        check_outputs()
        check_readmes()
    check_git()
    manual_items()
    print(f"\nResult: {counts['PASS']} passed, {counts['WARN']} warnings, {counts['FAIL']} failed")
    if counts["FAIL"]:
        print("Fix the FAIL lines first, then run this script again.")
    sys.exit(1 if counts["FAIL"] else 0)


if __name__ == "__main__":
    main()