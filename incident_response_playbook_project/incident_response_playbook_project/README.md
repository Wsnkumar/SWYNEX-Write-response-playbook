# Defensive Incident Response Playbook (Task 04)

## Project purpose
A simulated, offline cyber-security incident-response lab. It provides a written containment and escalation playbook plus a small CSV validation/triage utility. All sample records are synthetic. No live testing, account access, network scanning, or production-system interaction is performed.

## Folder structure
- `data/practice-data.csv` — 24 synthetic records, six required fields.
- `data/data-dictionary.csv` — field meanings, formats, and constraints.
- `data/validation-template.csv` — three test cases with expected/observed results and evidence.
- `src/analyze_alerts.py` — offline input validation and severity summary.
- `tests/empty-input.csv` — zero-row test input.
- `tests/invalid-input.csv` — invalid-severity test input.
- `docs/response-playbook.pdf` — full documentation.

## Run
Requires Python 3.9+; no third-party packages.
From this folder:
```bash
python src/analyze_alerts.py
python src/analyze_alerts.py --input tests/empty-input.csv
python src/analyze_alerts.py --input tests/invalid-input.csv
```
The third command intentionally exits with status 1 because the test input is invalid.

## Severity handling
- **Critical:** immediately notify incident lead and security operations; initiate approved containment decision.
- **High:** urgent analyst review; notify incident lead if compromise is plausible or scope expands.
- **Medium:** investigate in normal queue; escalate on corroborating evidence or impact.
- **Low:** record and monitor; close only with documented rationale.

## Safety boundary
This is a tabletop / simulated workflow. Any real isolation, account disabling, blocking, or evidence collection must be approved and performed by authorized staff under the organization's procedures. Never execute containment actions from this project script.
