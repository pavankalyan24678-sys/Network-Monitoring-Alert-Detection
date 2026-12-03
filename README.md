# Network Monitoring Starter

Offline incident triage demonstration: reads synthetic interface metrics and reports actionable alerts. No external host probes or credentials required.

```
python monitor.py samples/interfaces.csv
python -m unittest discover -s tests -v
```

Alert rules (illustrative): administratively/operationally down interface, error counts above threshold, utilization > 85%. These are examples, not universal production thresholds.

Extend it with authorized SNMPv3 polling, log ingestion, Grafana charts, ServiceNow ticket workflows, and an RCA document after mastering the fundamentals.
