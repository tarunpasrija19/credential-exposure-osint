# Analyst handoff

1. **Verify source.** Record the original publisher, notice date, scope and any common origin. Retain a reference instead of copying exposed data. Reassess if the provider issues a correction.
2. **Match identity.** Have the directory owner check whether the affected identity is active and in scope. Resolve aliases and recycled names before requesting action.
3. **Recovery.** The identity team verifies the user through an established channel, follows approved recovery policy and checks existing sessions. For privileged access, involve the PAM owner and preserve a working emergency access path.
4. **Incident response.** Preserve the session timeline and notify the incident lead. Coordinate approved containment and review subsequent access. Record who authorized recovery and when normal access was verified.

## Worked example · E05

- Observation — An investigator independently confirmed unauthorized use of an existing account.
- Assessment — High confidence in misuse. Low confidence that the original post explains how it happened.
- Mapping — [MITRE ATT&CK T1078, Valid Accounts](https://attack.mitre.org/techniques/T1078/) applies to the confirmed use. An exposure report alone cannot establish this technique.
- Closure — Record the investigator's reference, session review, recovery validation and monitoring owner. Leave the initial access mechanism unknown unless evidence supports it.

For the next shift, record the case ID, evidence grade, independent origins, confidence, action owner, review time and unresolved question. Never include secrets.
