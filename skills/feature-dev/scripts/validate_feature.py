#!/usr/bin/env python3
"""
Validate a feature implementation.

Runs various checks to ensure the feature is properly implemented:
- Type checking (if TypeScript)
- Linting
- Tests
- Build verification

Usage:
    python validate_feature.py
    python validate_feature.py --check-types
    python validate_feature.py --run-tests
    python validate_feature.py --all
"""

import argparse
import subprocess
import sys
import os
import json
from pathlib import Path


class ValidationResult:
    def __init__(self, name: str):
        self.name = name
        self.passed = False
        self.output = ""
        self.error = ""

    def __str__(self):
        status = "PASS" if self.passed else "FAIL"
        return f"[{status}] {self.name}"


def run_command(cmd: list, cwd: str = None) -> tuple:
    """Run a command and return (success, stdout, stderr)."""
    try:
        result = subprocess.run(
            cmd,
            cwd=cwd,
            capture_output=True,
            text=True,
            timeout=120
        )
        return (
            result.returncode == 0,
            result.stdout,
            result.stderr
        )
    except subprocess.TimeoutExpired:
        return False, "", "Command timed out"
    except Exception as e:
        return False, "", str(e)


def detect_project_type(path: str = ".") -> dict:
    """Detect the type of project and available tools."""
    info = {
        "type": "unknown",
        "has_typescript": False,
        "has_eslint": False,
        "has_jest": False,
        "has_vitest": False,
        "has_npm": False,
        "has_yarn": False,
        "has_pnpm": False,
        "package_manager": None
    }

    # Check for package.json
    package_json_path = Path(path) / "package.json"
    if package_json_path.exists():
        info["type"] = "node"

        with open(package_json_path) as f:
            pkg = json.load(f)

        deps = {
            **pkg.get("dependencies", {}),
            **pkg.get("devDependencies", {})
        }

        info["has_typescript"] = "typescript" in deps
        info["has_eslint"] = "eslint" in deps
        info["has_jest"] = "jest" in deps
        info["has_vitest"] = "vitest" in deps

        # Check for package manager
        if Path(path, "pnpm-lock.yaml").exists():
            info["has_pnpm"] = True
            info["package_manager"] = "pnpm"
        elif Path(path, "yarn.lock").exists():
            info["has_yarn"] = True
            info["package_manager"] = "yarn"
        elif Path(path, "package-lock.json").exists():
            info["has_npm"] = True
            info["package_manager"] = "npm"
        else:
            info["has_npm"] = True
            info["package_manager"] = "npm"

    # Check for Python
    elif Path(path, "pyproject.toml").exists() or Path(path, "setup.py").exists():
        info["type"] = "python"

    return info


def check_types(project_info: dict) -> ValidationResult:
    """Run TypeScript type checking."""
    result = ValidationResult("Type Check")

    if not project_info.get("has_typescript"):
        result.passed = True
        result.output = "TypeScript not detected, skipping"
        return result

    pm = project_info.get("package_manager", "npm")
    cmd = [pm, "run", "type-check"] if pm != "npm" else ["npm", "run", "type-check"]

    # First try type-check script
    success, stdout, stderr = run_command(cmd)

    if not success and "missing script" in stderr.lower():
        # Fallback to tsc --noEmit
        cmd = ["npx", "tsc", "--noEmit"]
        success, stdout, stderr = run_command(cmd)

    result.passed = success
    result.output = stdout
    result.error = stderr
    return result


def check_lint(project_info: dict) -> ValidationResult:
    """Run linting."""
    result = ValidationResult("Lint Check")

    if not project_info.get("has_eslint"):
        result.passed = True
        result.output = "ESLint not detected, skipping"
        return result

    pm = project_info.get("package_manager", "npm")
    cmd = [pm, "run", "lint"] if pm != "npm" else ["npm", "run", "lint"]

    success, stdout, stderr = run_command(cmd)

    if not success and "missing script" in stderr.lower():
        cmd = ["npx", "eslint", ".", "--ext", ".ts,.tsx,.js,.jsx"]
        success, stdout, stderr = run_command(cmd)

    result.passed = success
    result.output = stdout
    result.error = stderr
    return result


def check_tests(project_info: dict) -> ValidationResult:
    """Run tests."""
    result = ValidationResult("Tests")

    pm = project_info.get("package_manager", "npm")

    if project_info.get("has_vitest"):
        cmd = ["npx", "vitest", "run"]
    elif project_info.get("has_jest"):
        cmd = ["npx", "jest"]
    else:
        cmd = [pm, "run", "test"] if pm != "npm" else ["npm", "run", "test"]

    success, stdout, stderr = run_command(cmd)
    result.passed = success
    result.output = stdout
    result.error = stderr
    return result


def check_build(project_info: dict) -> ValidationResult:
    """Run build."""
    result = ValidationResult("Build")

    pm = project_info.get("package_manager", "npm")
    cmd = [pm, "run", "build"] if pm != "npm" else ["npm", "run", "build"]

    success, stdout, stderr = run_command(cmd)
    result.passed = success
    result.output = stdout
    result.error = stderr
    return result


def print_results(results: list) -> bool:
    """Print validation results and return overall success."""
    print("\n" + "=" * 50)
    print("VALIDATION RESULTS")
    print("=" * 50 + "\n")

    all_passed = True
    for result in results:
        print(result)
        if not result.passed:
            all_passed = False
            if result.error:
                print(f"  Error: {result.error[:200]}...")

    print("\n" + "-" * 50)
    if all_passed:
        print("All checks PASSED")
    else:
        print("Some checks FAILED")
    print("-" * 50 + "\n")

    return all_passed


def main():
    parser = argparse.ArgumentParser(
        description="Validate feature implementation"
    )
    parser.add_argument(
        "--check-types",
        action="store_true",
        help="Run type checking only"
    )
    parser.add_argument(
        "--check-lint",
        action="store_true",
        help="Run linting only"
    )
    parser.add_argument(
        "--run-tests",
        action="store_true",
        help="Run tests only"
    )
    parser.add_argument(
        "--check-build",
        action="store_true",
        help="Run build only"
    )
    parser.add_argument(
        "--all",
        action="store_true",
        help="Run all checks (default)"
    )
    parser.add_argument(
        "--path",
        default=".",
        help="Project path (default: current directory)"
    )

    args = parser.parse_args()

    # If no specific check requested, run all
    run_all = args.all or not any([
        args.check_types, args.check_lint,
        args.run_tests, args.check_build
    ])

    print("Detecting project type...")
    project_info = detect_project_type(args.path)
    print(f"Project type: {project_info['type']}")
    print(f"Package manager: {project_info.get('package_manager', 'N/A')}")
    print()

    results = []

    if args.check_types or run_all:
        print("Running type check...")
        results.append(check_types(project_info))

    if args.check_lint or run_all:
        print("Running lint check...")
        results.append(check_lint(project_info))

    if args.run_tests or run_all:
        print("Running tests...")
        results.append(check_tests(project_info))

    if args.check_build or run_all:
        print("Running build...")
        results.append(check_build(project_info))

    all_passed = print_results(results)
    sys.exit(0 if all_passed else 1)


if __name__ == "__main__":
    main()
