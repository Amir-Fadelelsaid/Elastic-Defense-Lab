# Elastic Defend · Windows endpoint triage

This lab uses the harmless EICAR test file on a Windows EC2 instance to examine how an endpoint alert moves from Elastic Defend into an analyst's investigation.

## Investigation sequence

1. **Check coverage.** Restrict remote access to the lab, enroll the Windows host through Fleet and confirm recent telemetry in the Hosts view.
2. **Find the alert.** Select the exercise time range in Elastic Security. Search the Alerts view using the example Kibana filter below. Replace the hostname with the enrolled host.
3. **Reconstruct the event.** Pivot from the alert to Timeline. Match the timestamp, file path, parent process and action to the authorized test.
4. **Verify the outcome.** Look for prevention or quarantine details in the endpoint record. An alert by itself establishes detection only. Investigate unexpected processes or paths before closing.

```text
host.name : "LAB-WIN01" and (file.name : "eicar.com" or message : "EICAR")
```

If the test file was renamed or the alert omits the message, start with the host alone. Check whether a different endpoint control intercepted the file first.

## Original lab screenshots

These links open the original Google Drive captures. Access depends on their sharing settings.

- [User Screenshot (Elastic SIEM User Management)](https://drive.google.com/file/d/1Kk5yyJEJ_DxJ36y_9y-SC74H1_NAlKRD/view?usp=sharing)
- [Hosts View in Elastic SIEM](https://drive.google.com/file/d/1GQNUSHXbciwXyfIOuhZHj5qJTNDsGRI9/view?usp=sharing)
- [Untitled Timeline in Elastic SIEM](https://drive.google.com/file/d/1nDvQ1HoXrBRKuE0BsTSQ87HcYjm4hOwx/view?usp=sharing)
- [Event Details in Elastic SIEM](https://drive.google.com/file/d/1dR21v0HYtuD5mQ5DWWBo9_lyF36v2inf/view?usp=sharing)
- [Alerts with Malware Prevention Alert Highlighted](https://drive.google.com/file/d/179LcDVCNNbmTMTEfYh9yhzsQXrHj5XbQ/view?usp=sharing)
- [Endpoint Security Rule for Elastic Defend](https://drive.google.com/file/d/15FSrPMJeq8mO9OeuS0rzIJWSZfkyD3ar/view?usp=sharing)
- [AWS EC2 Instance Monitoring](https://drive.google.com/file/d/14IQWTfCx8gi2zyeRC-juscq9BKAlk2iB/view?usp=sharing)
- [AWS EC2 Resources Page](https://drive.google.com/file/d/1g1P31RGXx-OKUkWze8xlT8v1uODjenaL/view?usp=sharing)

## Case record

Use [the triage worksheet](triage.md) to separate expected test behavior from observed evidence. Remove the test artifact and retire temporary EC2 resources after review.

## Detection engineering extension

- [Candidate Elastic KQL filters and MITRE ATT&CK mappings](detection-engineering/queries.md)
- [Offline Python detection logic and six synthetic tests](detection-engineering/test_detections.py)
- [Automated validation history](https://github.com/Amir-Fadelelsaid/Elastic-Defense-Lab/actions/workflows/detection-check.yml)

Run `python detection-engineering/test_detections.py` from the repository root with Python 3.12. The checks exercise a simplified Python model against synthetic events, not a live Elastic deployment or the KQL engine. The original endpoint investigation is separate from these checks.
