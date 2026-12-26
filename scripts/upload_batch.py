#!/usr/bin/env python3
"""
Upload the next N solved LeetCode problems from /home/john/dsa-prep/problems/
into this repository, creating exactly 1 commit per problem.

Usage:
  python3 scripts/upload_batch.py --count 10
  python3 scripts/upload_batch.py --count 10 --push
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
from datetime import datetime, timezone
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SOURCE_ROOT = Path("/home/john/dsa-prep")
SOURCE_MANIFEST = SOURCE_ROOT / "problems" / "manifest.json"
PROGRESS_FILE = REPO_ROOT / "progress.json"
ROOT_README = REPO_ROOT / "README.md"
DEST_PROBLEMS = REPO_ROOT / "problems"


def git(*args: str) -> None:
    subprocess.run(["git", "-C", str(REPO_ROOT), *args], check=True)


def load_progress() -> list[int]:
    if not PROGRESS_FILE.exists():
        return []
    return json.loads(PROGRESS_FILE.read_text(encoding="utf-8"))


def save_progress(ids: list[int]) -> None:
    PROGRESS_FILE.write_text(json.dumps(ids, indent=2) + "\n", encoding="utf-8")


def write_root_readme(uploaded: list[dict], total: int) -> None:
    easy = sum(1 for p in uploaded if p["difficulty"] == "Easy")
    med = sum(1 for p in uploaded if p["difficulty"] == "Medium")
    hard = sum(1 for p in uploaded if p["difficulty"] == "Hard")

    rows = []
    for p in uploaded:
        folder = f"problems/{int(p['id']):04d}-{p['slug']}"
        lang = p.get("lang_verbose") or p.get("lang") or ""
        runtime = p.get("runtime") or ""
        rows.append(
            f"| {p['id']} | [{p['title']}]({folder}/) | {p['difficulty']} | {lang} | {runtime} | [LeetCode]({p['leetcode_url']}) |"
        )

    content = f"""# LeetCode Solutions

Daily archive of my accepted LeetCode submissions (**10 problems/day, 1 commit per problem**).

## Progress
- **Uploaded:** {len(uploaded)} / {total}
- **Easy:** {easy} | **Medium:** {med} | **Hard:** {hard}

## Problems

| # | Problem | Difficulty | Language | Runtime | Link |
|---:|---|---|---|---|---|
{chr(10).join(rows)}
"""
    ROOT_README.write_text(content, encoding="utf-8")


def write_problem_readme(dest_dir: Path, p: dict) -> None:
    lang = p.get("lang_verbose") or p.get("lang") or ""
    runtime = p.get("runtime") or "—"
    memory = p.get("memory") or "—"
    sol_file = p["solution_file"]
    content = f"""# LC {p['id']}: {p['title']}

- **Difficulty:** {p['difficulty']}
- **Language:** {lang}
- **Runtime:** {runtime}
- **Memory:** {memory}
- **Problem:** [LeetCode]({p['leetcode_url']})
- **Solution:** [`{sol_file}`](./{sol_file})
"""
    (dest_dir / "README.md").write_text(content, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Upload next batch of LeetCode problems (1 commit each).")
    parser.add_argument("--count", type=int, default=10, help="Number of problems to upload (default: 10).")
    parser.add_argument("--push", action="store_true", help="Push commits to origin main after committing.")
    args = parser.parse_args()

    manifest = json.loads(SOURCE_MANIFEST.read_text(encoding="utf-8"))
    manifest.sort(key=lambda p: int(p["id"]))
    by_id = {int(p["id"]): p for p in manifest}

    done_ids = load_progress()
    done_set = set(done_ids)
    pending = [p for p in manifest if int(p["id"]) not in done_set]
    batch = pending[: args.count]

    if not batch:
        print("All problems have already been uploaded!")
        return 0

    uploaded_meta = [by_id[i] for i in done_ids if i in by_id]
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")

    for p in batch:
        pid = int(p["id"])
        src_dir = SOURCE_ROOT / p["folder"]
        dest_dir = DEST_PROBLEMS / f"{pid:04d}-{p['slug']}"
        dest_dir.mkdir(parents=True, exist_ok=True)

        src_sol = src_dir / p["solution_file"]
        shutil.copy2(src_sol, dest_dir / p["solution_file"])
        write_problem_readme(dest_dir, p)

        done_ids.append(pid)
        uploaded_meta.append(p)
        save_progress(done_ids)
        write_root_readme(uploaded_meta, len(manifest))

        git("add", str(dest_dir.relative_to(REPO_ROOT)), "progress.json", "README.md")
        msg = f"Solve LC {pid}: {p['title']} ({p['difficulty']})"
        git("commit", "-m", msg)
        print(f"[{today}] Committed: {msg}")

    print(f"\nUploaded {len(batch)} problem(s). Total: {len(done_ids)}/{len(manifest)}.")
    if args.push:
        git("push", "-u", "origin", "main")
        print("Pushed to origin main.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
