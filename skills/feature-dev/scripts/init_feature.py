#!/usr/bin/env python3
"""
Initialize a new feature development session.

Creates a standardized todo list and optionally scaffolds feature structure.

Usage:
    python init_feature.py "Add user authentication"
    python init_feature.py "Add user authentication" --scaffold
"""

import argparse
import json
import sys
from datetime import datetime

def create_todo_list(feature_description: str) -> list:
    """Create a standardized 9-phase todo list for feature development."""
    phases = [
        {
            "phase": 1,
            "name": "Discovery",
            "tasks": [
                f"Understand feature requirements: {feature_description}",
                "Identify constraints and dependencies",
                "Confirm understanding with user"
            ]
        },
        {
            "phase": 2,
            "name": "Codebase Exploration",
            "tasks": [
                "Find similar features in codebase",
                "Map relevant architecture",
                "Identify key files to read",
                "Document patterns found"
            ]
        },
        {
            "phase": 3,
            "name": "Clarifying Questions",
            "tasks": [
                "Identify edge cases",
                "Clarify error handling requirements",
                "Define integration points",
                "Get user answers before proceeding"
            ]
        },
        {
            "phase": 4,
            "name": "Architecture Design",
            "tasks": [
                "Design minimal changes approach",
                "Design clean architecture approach",
                "Design pragmatic balance approach",
                "Present trade-offs to user",
                "Get user's chosen approach"
            ]
        },
        {
            "phase": 5,
            "name": "Implementation",
            "tasks": [
                "Get user approval before starting",
                "Implement types/interfaces",
                "Implement core logic",
                "Implement integration",
                "Follow codebase conventions"
            ]
        },
        {
            "phase": 6,
            "name": "Quality Review",
            "tasks": [
                "Review for simplicity/DRY",
                "Review for bugs/correctness",
                "Review for conventions",
                "Address identified issues"
            ]
        },
        {
            "phase": 7,
            "name": "Testing & Verification",
            "tasks": [
                "Run existing tests",
                "Add unit tests for new code",
                "Add integration tests",
                "Verify all tests pass",
                "Check for lint/type errors"
            ]
        },
        {
            "phase": 8,
            "name": "Documentation",
            "tasks": [
                "Update code comments",
                "Update documentation",
                "Prepare commit message"
            ]
        },
        {
            "phase": 9,
            "name": "Summary",
            "tasks": [
                "Summarize what was built",
                "Document key decisions",
                "List modified files",
                "Note suggested next steps"
            ]
        }
    ]
    return phases


def generate_markdown_todo(feature_description: str) -> str:
    """Generate a markdown todo list."""
    phases = create_todo_list(feature_description)

    lines = [
        f"# Feature Development: {feature_description}",
        f"Started: {datetime.now().strftime('%Y-%m-%d %H:%M')}",
        "",
        "## Progress",
        ""
    ]

    for phase in phases:
        lines.append(f"### Phase {phase['phase']}: {phase['name']}")
        for task in phase['tasks']:
            lines.append(f"- [ ] {task}")
        lines.append("")

    return "\n".join(lines)


def generate_json_todo(feature_description: str) -> str:
    """Generate a JSON todo list for programmatic use."""
    phases = create_todo_list(feature_description)

    todos = []
    for phase in phases:
        for task in phase['tasks']:
            todos.append({
                "phase": phase['phase'],
                "phase_name": phase['name'],
                "task": task,
                "status": "pending"
            })

    return json.dumps({
        "feature": feature_description,
        "created": datetime.now().isoformat(),
        "todos": todos
    }, indent=2)


def print_todo_for_claude(feature_description: str) -> None:
    """Print todo items in a format suitable for Claude's TodoWrite tool."""
    phases = create_todo_list(feature_description)

    print("\n=== Todo Items for Feature Development ===\n")
    print(f"Feature: {feature_description}\n")

    all_tasks = []
    for phase in phases:
        for i, task in enumerate(phase['tasks']):
            status = "in_progress" if phase['phase'] == 1 and i == 0 else "pending"
            all_tasks.append({
                "content": f"[Phase {phase['phase']}] {task}",
                "status": status,
                "activeForm": f"{phase['name']}: {task}"
            })

    print("Copy the following for TodoWrite tool:\n")
    print(json.dumps(all_tasks, indent=2, ensure_ascii=False))


def main():
    parser = argparse.ArgumentParser(
        description="Initialize a new feature development session"
    )
    parser.add_argument(
        "feature",
        help="Brief description of the feature to implement"
    )
    parser.add_argument(
        "--format",
        choices=["markdown", "json", "claude"],
        default="claude",
        help="Output format (default: claude)"
    )
    parser.add_argument(
        "--output",
        "-o",
        help="Output file (default: stdout)"
    )

    args = parser.parse_args()

    if args.format == "markdown":
        output = generate_markdown_todo(args.feature)
    elif args.format == "json":
        output = generate_json_todo(args.feature)
    else:  # claude
        print_todo_for_claude(args.feature)
        return

    if args.output:
        with open(args.output, "w") as f:
            f.write(output)
        print(f"Todo list written to {args.output}")
    else:
        print(output)


if __name__ == "__main__":
    main()
