# Identity operations workbook

| Scenario | Proposed control | Verification |
|---|---|---|
| Joiner | Create test account, assign department group, register MFA | Expected apps accessible |
| Mover | Review new duties, remove obsolete group; add approved group | Old access removed |
| Leaver | Disable account and review role/group assignments; revoke sessions as authorized | Sign-in denied in test tenant |
| Privilege | Separate administrative and regular accounts | Role assignment matches approved scope |

## Evidence to capture after completing the live lab
- [ ] Test group membership and expected access.
- [ ] MFA registration or test sign-in result.
- [ ] Pilot report-only policy, emergency exclusions, and What If result.
- [ ] Sanitized sign-in log review.
- [ ] Written access-review findings and resolution for each test identity.
- [ ] Document limitations, licensing needs, and rollback.
