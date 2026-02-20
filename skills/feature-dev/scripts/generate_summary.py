#!/usr/bin/env python3
"""
Generate a summary of changes for feature completion.

Analyzes git diff and generates:
- List of modified files
- Commit message draft
- Summary of changes

Usage:
    python generate_summary.py
    python generate_summary.py --since HEAD~3
    python generate_summary.py --format markdown
"""

import argparse
import subprocess
import sys
from pathlib import Path
from collections import defaultdict


def run_git_command(cmd: list) -> tuple:
    """Run a git command and return (success, output)."""
    try:
        result = subprocess.run(
            ["git"] + cmd,
            capture_output=True,
            text=True
        )
        return result.returncode == 0, result.stdout.strip()
    except Exception as e:
        return False, str(e)


def get_changed_files(since: str = None) -> dict:
    """Get list of changed files grouped by type."""
    if since:
        cmd = ["diff", "--name-status", since]
    else:
        cmd = ["diff", "--name-status", "--staged"]
        # If no staged changes, check unstaged
        success, output = run_git_command(cmd)
        if not output:
            cmd = ["diff", "--name-status"]

    success, output = run_git_command(cmd)
    if not success or not output:
        return {}

    changes = defaultdict(list)
    for line in output.split("\n"):
        if not line:
            continue
        parts = line.split("\t")
        if len(parts) >= 2:
            status, filepath = parts[0], parts[-1]
            status_map = {
                "A": "added",
                "M": "modified",
                "D": "deleted",
                "R": "renamed"
            }
            change_type = status_map.get(status[0], "changed")
            changes[change_type].append(filepath)

    return dict(changes)


def get_diff_stats(since: str = None) -> dict:
    """Get diff statistics."""
    if since:
        cmd = ["diff", "--stat", since]
    else:
        cmd = ["diff", "--stat", "--staged"]
        success, output = run_git_command(cmd)
        if not output:
            cmd = ["diff", "--stat"]

    success, output = run_git_command(cmd)
    if not success:
        return {}

    lines = output.strip().split("\n")
    if not lines:
        return {}

    # Parse the summary line (e.g., "5 files changed, 100 insertions(+), 20 deletions(-)")
    summary_line = lines[-1] if lines else ""

    stats = {
        "files_changed": 0,
        "insertions": 0,
        "deletions": 0
    }

    if "file" in summary_line:
        import re
        files_match = re.search(r"(\d+) file", summary_line)
        ins_match = re.search(r"(\d+) insertion", summary_line)
        del_match = re.search(r"(\d+) deletion", summary_line)

        if files_match:
            stats["files_changed"] = int(files_match.group(1))
        if ins_match:
            stats["insertions"] = int(ins_match.group(1))
        if del_match:
            stats["deletions"] = int(del_match.group(1))

    return stats


def categorize_files(files: list) -> dict:
    """Categorize files by their type/purpose."""
    categories = {
        "components": [],
        "services": [],
        "types": [],
        "tests": [],
        "config": [],
        "docs": [],
        "other": []
    }

    for filepath in files:
        path = Path(filepath)
        name = path.name.lower()
        parts = filepath.lower()

        if "test" in name or "__tests__" in parts or ".spec." in name:
            categories["tests"].append(filepath)
        elif "component" in parts or path.suffix in [".tsx", ".jsx"]:
            categories["components"].append(filepath)
        elif "service" in parts or "api" in parts:
            categories["services"].append(filepath)
        elif "type" in name or path.suffix == ".d.ts":
            categories["types"].append(filepath)
        elif name in ["package.json", "tsconfig.json", ".env", ".env.example"]:
            categories["config"].append(filepath)
        elif path.suffix == ".md" or "doc" in parts:
            categories["docs"].append(filepath)
        else:
            categories["other"].append(filepath)

    # Remove empty categories
    return {k: v for k, v in categories.items() if v}


def generate_commit_message(changes: dict, stats: dict) -> str:
    """Generate a draft commit message."""
    all_files = []
    for files in changes.values():
        all_files.extend(files)

    categories = categorize_files(all_files)

    # Determine the type of change
    if stats.get("files_changed", 0) == 1:
        change_type = "fix" if "fix" in all_files[0].lower() else "feat"
    elif categories.get("tests") and len(categories) == 1:
        change_type = "test"
    elif categories.get("docs") and len(categories) == 1:
        change_type = "docs"
    else:
        change_type = "feat"

    # Generate subject line
    if len(all_files) == 1:
        subject = f"{change_type}: update {Path(all_files[0]).name}"
    else:
        # Find common directory
        common_parts = []
        for part in Path(all_files[0]).parts:
            if all(part in Path(f).parts for f in all_files):
                common_parts.append(part)

        if common_parts:
            subject = f"{change_type}: update {'/'.join(common_parts[-2:])}"
        else:
            subject = f"{change_type}: implement feature changes"

    # Generate body
    body_lines = []

    if changes.get("added"):
        body_lines.append("Added:")
        for f in changes["added"][:5]:
            body_lines.append(f"  - {f}")
        if len(changes["added"]) > 5:
            body_lines.append(f"  - ... and {len(changes['added']) - 5} more")

    if changes.get("modified"):
        body_lines.append("Modified:")
        for f in changes["modified"][:5]:
            body_lines.append(f"  - {f}")
        if len(changes["modified"]) > 5:
            body_lines.append(f"  - ... and {len(changes['modified']) - 5} more")

    if changes.get("deleted"):
        body_lines.append("Deleted:")
        for f in changes["deleted"]:
            body_lines.append(f"  - {f}")

    body = "\n".join(body_lines)

    return f"""{subject}

{body}

Stats: {stats.get('files_changed', 0)} files, +{stats.get('insertions', 0)}/-{stats.get('deletions', 0)}
"""


def generate_markdown_summary(changes: dict, stats: dict) -> str:
    """Generate a markdown summary."""
    all_files = []
    for files in changes.values():
        all_files.extend(files)

    categories = categorize_files(all_files)

    lines = [
        "# Feature Summary",
        "",
        "## Statistics",
        f"- Files changed: {stats.get('files_changed', 0)}",
        f"- Lines added: {stats.get('insertions', 0)}",
        f"- Lines removed: {stats.get('deletions', 0)}",
        "",
        "## Changes by Type",
        ""
    ]

    for change_type, files in changes.items():
        lines.append(f"### {change_type.title()}")
        for f in files:
            lines.append(f"- `{f}`")
        lines.append("")

    lines.extend([
        "## Changes by Category",
        ""
    ])

    for category, files in categories.items():
        lines.append(f"### {category.title()}")
        for f in files:
            lines.append(f"- `{f}`")
        lines.append("")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(
        description="Generate summary of feature changes"
    )
    parser.add_argument(
        "--since",
        help="Git ref to compare against (e.g., HEAD~3, main)"
    )
    parser.add_argument(
        "--format",
        choices=["text", "markdown", "commit"],
        default="text",
        help="Output format (default: text)"
    )

    args = parser.parse_args()

    changes = get_changed_files(args.since)
    stats = get_diff_stats(args.since)

    if not changes:
        print("No changes detected")
        sys.exit(0)

    if args.format == "markdown":
        print(generate_markdown_summary(changes, stats))
    elif args.format == "commit":
        print(generate_commit_message(changes, stats))
    else:
        # Text format
        print("=" * 50)
        print("FEATURE CHANGE SUMMARY")
        print("=" * 50)
        print()
        print(f"Files changed: {stats.get('files_changed', 0)}")
        print(f"Lines added: {stats.get('insertions', 0)}")
        print(f"Lines removed: {stats.get('deletions', 0)}")
        print()

        for change_type, files in changes.items():
            print(f"{change_type.upper()}:")
            for f in files:
                print(f"  {f}")
            print()

        print("-" * 50)
        print("SUGGESTED COMMIT MESSAGE:")
        print("-" * 50)
        print(generate_commit_message(changes, stats))


if __name__ == "__main__":
    main()
