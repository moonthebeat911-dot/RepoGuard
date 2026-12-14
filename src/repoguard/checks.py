"""Repository checks and report models."""
from dataclasses import asdict, dataclass
from pathlib import Path


@dataclass(frozen=True)
class CheckResult:
    key: str
    label: str
    passed: bool
    detail: str

    def to_dict(self) -> dict[str, object]:
        return asdict(self)


CHECKS = (
    ("readme", ("README", "README.md", "README.rst", "README.txt"), "Project overview and setup instructions"),
    ("license", ("LICENSE", "LICENSE.md", "LICENSE.txt", "LICENCE", "LICENCE.md"), "Terms explaining how the project may be used"),
    ("contributing", ("CONTRIBUTING", "CONTRIBUTING.md", "CONTRIBUTING.rst"), "Guidance for contributors"),
    ("code_of_conduct", ("CODE_OF_CONDUCT", "CODE_OF_CONDUCT.md"), "Community behaviour expectations"),
    ("security", ("SECURITY", "SECURITY.md", "SECURITY.txt"), "Instructions for reporting vulnerabilities"),
    ("gitignore", (".gitignore",), "Files excluded from version control"),
)

MANIFESTS = ("pyproject.toml", "setup.py", "setup.cfg", "package.json",
             "Cargo.toml", "go.mod", "pom.xml", "build.gradle", "*.csproj")


def _has_manifest(root: Path) -> bool:
    return any(bool(list(root.glob(name))) if "*" in name else (root / name).is_file()
               for name in MANIFESTS)


def inspect_repository(path: str | Path) -> list[CheckResult]:
    """Inspect a local repository and return a stable list of checks."""
    root = Path(path).expanduser().resolve()
    if not root.exists():
        raise FileNotFoundError(f"Repository path does not exist: {root}")
    if not root.is_dir():
        raise NotADirectoryError(f"Repository path is not a directory: {root}")

    results = []
    for key, candidates, detail in CHECKS:
        found = next((name for name in candidates if (root / name).is_file()), None)
        results.append(CheckResult(key, key.replace("_", " ").title(), found is not None,
                                   f"Found {found}" if found else detail))

    test_dir = next((name for name in ("tests", "test") if (root / name).is_dir()), None)
    results.append(CheckResult("tests", "Tests", test_dir is not None,
                               f"Found {test_dir}/ directory" if test_dir else "No tests/ or test/ directory found"))

    workflows = root / ".github" / "workflows"
    workflow_files = sorted(p.name for p in workflows.glob("*.y*ml")) if workflows.is_dir() else []
    results.append(CheckResult("ci", "Continuous integration", bool(workflow_files),
                               f"Found workflow: {workflow_files[0]}" if workflow_files else
                               "No workflow found in .github/workflows/"))

    manifest = _has_manifest(root)
    results.append(CheckResult("manifest", "Project manifest", manifest,
                               "Found a recognised project manifest" if manifest else
                               "No recognised project manifest found"))
    return results


def score(results: list[CheckResult]) -> int:
    """Return the percentage of checks passed, rounded to the nearest integer."""
    return round(sum(r.passed for r in results) / len(results) * 100) if results else 100


def markdown_report(path: str | Path, results: list[CheckResult]) -> str:
    passed = sum(r.passed for r in results)
    lines = [f"# RepoGuard report: {Path(path).expanduser().resolve().name}", "",
             f"**Score:** {score(results)}% ({passed}/{len(results)} checks passed)", "",
             "| Status | Check | Details |", "|---|---|---|"]
    for result in results:
        detail = result.detail.replace("|", r"\\|")
        lines.append(f"| {'PASS' if result.passed else 'MISSING'} | {result.label} | {detail} |")
    lines.extend(["", "> Presence checks only; this is not a security audit or certification.", ""])
    return "\n".join(lines)
