# Credential exposure and OSINT research

Independent study · June 2022 – May 2023 · Public reconstruction, December 2026

**Decision.** A report claims that an account was exposed. Should the team collect more evidence, initiate recovery or escalate an incident?

This offline exercise uses six invented records. It takes no passwords, identifiers or network input. The historical dates describe the study period. These examples illustrate the method and are not historical incident records.

## Reproduce

With Python 3.10 or newer, run from the checkout root.

```sh
python run.py
python -m unittest -v
```

[Sample observations](cases.csv) → [decision rules](run.py) → [response and closure](RESPONSE.md)

## Findings

Two cases need source verification, one needs identity matching, two go to recovery and one goes to incident response. The two posts in E02 repeat a single claim. In E05, a confirmed unauthorized session warrants immediate escalation even though the original report remains weak.

## Evidence model

| Grade | Evidence | Limitation |
|---|---|---|
| A | Verified first-party notice | Establishes the scope stated in the notice only |
| B | Attributable secondary report | Seek independent corroboration |
| C | Unverified repost | Never count copies as independent evidence |

A matched account and reliable exposure evidence justify recovery review. Privileged status changes the queue within recovery. Confirmed unauthorized activity takes priority over uncertainty about the original report. The flag for confirmed misuse represents a prior human investigation. This tool cannot make that finding.

**Challenge** — Change E02 from one origin to two in a disposable copy. Only change that field if you can document separate provenance. Expect recovery review instead of source verification. A false independence assumption can cause unnecessary disruption.

[Portfolio](https://tarunpasrija19.github.io/#timeline) · [Related impersonation assessment](https://github.com/tarunpasrija19/identity-impersonation-risk)
