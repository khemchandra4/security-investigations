# Logging | Deduplicating nested Active Directory group membership

**Red Team | HTB Machine | Windows and Active Directory (Enumeration snapshot)**

I first saw IIS on Logging alongside Kerberos, LDAP, and the Global Catalog, placing the web server inside an Active Directory domain. This snapshot checks how nested group membership behaves in the exported directory JSON — specifically using the group with the longest direct member list (`G14`, the built-in **Denied RODC Password Replication Group**).

## Rebuilding the membership list

The export contained one domain, one computer, 14 user objects and 57 groups. I joined each member identifier back to its object before counting accounts. That mattered because the same identifier could appear in several lists.

| Member type | Entries across all groups | Distinct objects |
| --- | ---: | ---: |
| User | 16 | 8 |
| Group | 16 | 12 |
| Computer | 3 | 1 |

Only 19 groups had explicit members in this snapshot. I replaced the identifiers with consistent labels in the [35 membership records](../evidence/logging-membership.csv). The first column is the containing group. Reading a row backwards reverses the meaning of the relationship.

## Following G14 (default RODC replication group)

`G14` corresponds to Active Directory's default **Denied RODC Password Replication Group**, so its membership is built-in hardening rather than a custom misconfiguration. It makes a clean test case for nested resolution because it lists one direct user (`U11`) alongside seven groups, four of which contain overlapping user objects.

```text
G14 (Denied RODC Password Replication Group)
  U11
  G23 -> U13
  G26 -> U02, U13
  G28 -> U13
  G29 -> U13
```

That leaves three other branches. `G27` contained the computer `C01`. `G13` and `G30` had no explicit members in the export. None added a user.

I checked the count directly against the CSV from the repository root.

```python
import csv
from collections import defaultdict

members = defaultdict(list)
with open("evidence/logging-membership.csv") as source:
    for row in csv.DictReader(source):
        members[row["group"]].append(row["member"])

direct = members["G14"]
users = [m for m in direct if m.startswith("U")]
for group in direct:
    if group.startswith("G"):
        users.extend(m for m in members[group] if m.startswith("U"))
print(len(direct), len(users), sorted(set(users)))
```

```text
8 6 ['U02', 'U11', 'U13']
```

The eight direct entries expand to six user paths and **three distinct users**. Counting only direct users misses two accounts; counting every path counts `U13` four times.

Because `G14` is a default RODC group, this graph checks nested-resolution logic rather than proving a privilege-escalation path. Separating built-in AD groups from custom privilege groups prevents false-positive findings during directory triage.

## Domain findings from SMB and LDAP enumeration

Beyond the group-membership snapshot, the preserved directory, SMB logs, and notes surfaced several concrete Active Directory issues:

- **SMB share access (`wallace.everette`):** Authenticated enumeration against `DC01` showed `READ` access to `Logs`, `NETLOGON`, `SYSVOL`, and `IPC$`, while `WSUSTemp` returned `NO ACCESS`. SMB signing was required and SMBv1 was disabled.
- **Credential exposed in a trace file:** Reading `IdentitySync_Trace_20260219.log` from the `Logs` share disclosed a hardcoded `svc_recovery` bind credential (redacted here).
- **Restriction mismatch on `svc_recovery`:** Although the directory snapshot marked `svc_recovery` enabled, both SMB and LDAP authentication failed with `STATUS_ACCOUNT_RESTRICTION` / LDAP `AcceptSecurityContext error, data 52f` — consistent with account/logon restrictions overriding the raw enabled flag.
- **Privileged groups and hosts:** RID enumeration and the directory JSON identified `Emergency Recovery`, `WSUS Administrators`, `WSUS Reporters`, `toby.brynleigh` inside `Administrators` (alongside nested `Domain Admins` / `Enterprise Admins`), and notes naming `HR01.logging.htb` as an internal SQL host.

I used the [IdentitySync state changes](logging.md) separately to time the service interruption.

[Red Team](../README.md#red-team)
