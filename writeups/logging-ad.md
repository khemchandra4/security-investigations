# Logging | One direct user, three users through nested groups

**Red Team | HTB Machine | Windows and Active Directory**

I first saw IIS on Logging. Kerberos, LDAP and the Global Catalog on the same host put the web server in a domain context. When I opened the directory export, the group with the longest member list had eight entries. Only one was a user.

## Rebuilding the membership list

The export contained one domain, one computer, 14 user objects and 57 groups. I joined each member identifier back to its object before counting accounts. That mattered because the same identifier could appear in several lists.

| Member type | Entries across all groups | Distinct objects |
| --- | ---: | ---: |
| User | 16 | 8 |
| Group | 16 | 12 |
| Computer | 3 | 1 |

Only 19 groups had explicit members in this snapshot. I replaced the identifiers with consistent labels in the [35 membership records](../evidence/logging-membership.csv). The first column is the containing group. Reading a row backwards reverses the meaning of the relationship.

## Following G14

G14 contained U11 directly, alongside seven groups. I followed those groups one level further. Four contained users, and the same user kept appearing.

```text
G14
  U11
  G23 -> U13
  G26 -> U02, U13
  G28 -> U13
  G29 -> U13
```

That leaves three other branches. G27 contained the computer C01. G13 and G30 had no explicit members in the export. None added a user.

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

The eight direct entries gave me six paths to user objects and **three distinct users**. Counting only direct users missed two accounts. Counting every path counted U13 four times. The export establishes membership, while an actual logon or service action needs its own event record. I used the [IdentitySync state changes](logging.md) to time the service interruption separately.

[Red Team](../README.md#red-team)
