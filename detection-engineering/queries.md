# Endpoint detection queries

Example KQL filters for Elastic Security using ECS process telemetry. Set the time range and restrict the data view to authorized Windows endpoints.

## Encoded PowerShell (MITRE ATT&CK T1059.001)

```text
event.category: process and process.name: (powershell.exe or pwsh.exe) and process.args: ("-enc" or "-encodedcommand")
```

## Office spawning a shell (MITRE ATT&CK T1059)

```text
event.category: process and process.parent.name: (winword.exe or excel.exe or outlook.exe) and process.name: (cmd.exe or powershell.exe or pwsh.exe)
```

Investigate command line, user, parent process, signature and host context. Legitimate administrative activity can match. Confirm field mappings and case handling in the deployed Elastic data view. These are candidate filters, not deployed or validated Elastic rules. The offline Python tests approximate their intent; they do not execute KQL or validate Elasticsearch behavior.

Run from repository root: `python detection-engineering/test_detections.py`. Fixtures are synthetic and contain no actual malicious payload.
