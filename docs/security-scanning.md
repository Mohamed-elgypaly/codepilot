# CodePilot Shield

CodePilot Shield is a read-only static scanner for files already indexed in a
workspace project. It combines exact signatures with conservative heuristics to
surface webshells, encoded payloads, reverse shells, embedded keys, and
high-risk executable extensions without executing code or making network calls.

## What it checks

- Exact signatures: EICAR test string, PHP webshell command/eval patterns,
  base64-decoded request data, encoded PowerShell execution, `/dev/tcp` reverse
  shells, embedded private keys, and AWS access key identifiers.
- Heuristics: long base64 blobs, dynamic `eval`/`exec`, environment values near
  network calls, credential-like values near outbound HTTP, and high-risk
  executable extensions.

## API

`GET /workspaces/api/projects/<project_id>/security-scan`

Requires login and ownership of the project. Projects still indexing return
`409`. The response includes `risk_level`, `files_scanned`, `files_skipped`,
`counts`, `findings`, and cap flags.

Finding fields: `path`, `line`, `rule_id`, `name`, `severity`, `confidence`,
`description`, `recommendation`, `excerpt`. Matched text is redacted in excerpts.

`confidence` is `confirmed` for exact signatures and `suggestion` for heuristics.

## Project explorer

Open a ready project and choose the **Shield** tab to run a scan on demand. The
view shows risk level, scanned file count, and each finding with severity,
confidence, path/line, explanation, and remediation. Matched text is redacted.
The scan button re-runs the read-only scan at any time.

## Automatic import scan

When `MALWARE_SCAN_ENABLED=1`, every completed import (archive, GitHub, or
scaffold) runs a bounded scan in the background worker or request. Results are
recorded as a `security.scan.run` activity event and a `security.scan.completed`
real-time event. High and critical results also create a `security_alert`
notification linking directly to the project's Shield tab.

## Configuration

| Variable | Default | Purpose |
| --- | --- | --- |
| `MALWARE_SCAN_ENABLED` | `1` | Enable the scan endpoint and automatic import scans |
| `MALWARE_SCAN_MAX_FILES` | `500` | Maximum indexed files scanned per request |
| `MALWARE_SCAN_MAX_CHARS` | `200000` | Characters scanned per file |
| `MALWARE_SCAN_MAX_FINDINGS` | `100` | Findings returned per request |

## Safety model

- Only text already stored in `ProjectFile.content` is inspected.
- Binary and oversized files are counted as skipped; their bytes are never read.
- No code execution, subprocesses, filesystem writes, or network requests occur.
- File counts, per-file content, and returned findings are hard-capped.

## Interpretation

A scan is a triage aid, not an antivirus verdict. `confirmed` means an exact
signature was present; `suggestion` means a heuristic needs human review. A
`clean` result means no rule matched within the scanned text, not that a file is
guaranteed safe.
