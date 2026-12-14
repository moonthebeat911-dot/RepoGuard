# RepoGuard

A lightweight, dependency-free command-line tool for checking the health of open-source repositories.

## Features
- Checks for README, licence, contribution guide, code of conduct and security policy.
- Looks for tests, CI workflows, project manifests and .gitignore.
- Produces text, Markdown or JSON reports.
- Supports --strict for CI pipelines.
- Uses only the Python standard library.

## Requirements
Python 3.10 or newer.

## Install
```bash
git clone https://github.com/moonthebeat911-dot/RepoGuard.git
cd RepoGuard
python -m pip install .
```

## Usage
```bash
repoguard .
repoguard /path/to/project
repoguard . --format markdown --output report.md
repoguard . --format json --output report.json
repoguard . --strict
```

## Checks
RepoGuard checks for a README, licence, CONTRIBUTING guide, CODE_OF_CONDUCT, SECURITY policy, tests directory, GitHub Actions workflow, recognised project manifest and .gitignore.

The score is a checklist indicator only. RepoGuard checks presence, not content quality, security, or project certification.

## Development
```bash
python -m unittest discover -s tests -v
python -m repoguard .
```

Contributions are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md). Released under the MIT Licence.
