# Sample Vulnerable Notes App (`test_samples/vuln_notes_app`)

Minimal zero-dependency Python repository intentionally containing two vulnerabilities for testing SecManager **04 Remediate & Draft PR**:

1. **SQL Injection (`CWE-89`)** in `app.py` (`search_notes`)
2. **Path Traversal (`CWE-22`)** in `app.py` (`read_attachment`)

Run regression tests:
```bash
python3 -m unittest test_app.py
```
