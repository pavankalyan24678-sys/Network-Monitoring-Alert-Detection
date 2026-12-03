# LOCAL TEST — 03-network-monitoring (Windows)

Requires Python 3.10+.

1. Extract ZIP into its own folder.
2. Open PowerShell in `03-network-monitoring`.
3. Run `python -m unittest discover -s tests -v`.
4. Run `python monitor.py samples/interfaces.csv`.
5. Compare results against the README; document your own test outputs in `LOCAL_TEST_RESULT.md`.
6. Only publish after your local test succeeds and you have reviewed files for secrets and confidential data.

These are offline or local demonstration projects, not production monitoring or verified live device integrations.
