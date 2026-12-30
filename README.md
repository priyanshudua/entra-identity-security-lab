# Microsoft Entra Identity Security Lab

An identity and access management (IAM) portfolio starter using a fictional organization. It exercises least privilege, role review, joiner/mover/leaver workflows and Conditional Access planning.

**Status:** Offline identity audit tested on synthetic users. No live tenant configuration or MFA validation is claimed.

## Architecture
```mermaid
flowchart LR
  H[Joiner / mover / leaver requests] --> I[Entra identity directory]
  I --> G[Groups and roles]
  I --> P[Conditional Access]
  P --> R[Sign-in review]
  G --> A[Access review]
```

## Offline demo
Python 3.10+, no third-party packages:
```bash
python review.py sample_identities.json
python -m unittest -v
```
The script identifies synthetic privileged identities without MFA readiness, disabled accounts retaining privileged assignments, and active contractors past their expiry date. MFA readiness is not evidence that MFA was used in an actual sign-in.

## Live lab plan — disposable tenant only
Requires an authorized test tenant and appropriate Entra licensing (Conditional Access generally requires P1 or equivalent). Do not buy or change any tenant subscription without approval.
1. Create separate pilot identities and groups for departments and contractors.
2. Document a joiner, role-change and leaver request. Apply only the test group's required access and verify it.
3. Register a test identity for MFA; record sanitized evidence.
4. Keep documented emergency-access accounts. In Conditional Access, build a pilot-group MFA policy with emergency exclusions and report-only mode. The sample policy JSON is planning data, not an API deployment object.
5. Use What If and sign-in logs to examine policy outcomes. Never enable a broad production policy for a portfolio exercise.
6. Review role assignments and remove unnecessary privilege from test identities. Record approval/rollback steps.
7. Export sanitized evidence manually; never publish real tenant IDs, user emails, tokens, or secrets.

## Files
- `review.py` — offline access review
- `sample_identities.json` — synthetic directory
- `conditional-access-plan.json` — human-readable report-only pilot plan
- `ACCESS-REVIEW.md` — joiner/mover/leaver and evidence workbook
- `test_review.py` — automated tests

## References
- [Microsoft Entra Conditional Access](https://learn.microsoft.com/en-us/entra/identity/conditional-access/overview)
- [Microsoft Entra role-based access control](https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/)
- [Microsoft Entra access reviews](https://learn.microsoft.com/en-us/entra/id-governance/access-reviews-overview)

Original AI-assisted training starter. No production access or external portfolio evidence is included.
