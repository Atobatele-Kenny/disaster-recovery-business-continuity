# Disaster Recovery & Business Continuity

This reference models the recovery of a synthetic application estate after loss of its primary region. I distinguish recovery of infrastructure from recovery of usable business services: a running VM is not evidence that a transaction can be completed or that data loss is acceptable.

```mermaid
flowchart LR
 P[Primary region] --> B[Independent backup copies]
 P -. asynchronous replication .-> S[Secondary region]
 B --> V[Restore and integrity verification]
 S --> V
 V --> D[Database acceptance]
 D --> A[Application acceptance]
 A --> T[Traffic cutover]
```

The executable lab combines a dependency-aware recovery schedule, recovery objective evaluation and a real local SQLite backup/restore exercise. A separate Terraform root models Azure storage replication and retention controls. It does not implement regional application failover.

## Run the simulation

```bash
python3 -m unittest discover -s tests -v
python3 -m recovery.simulate examples/regional-outage.json
python3 -m recovery.backup_lab
terraform -chdir=terraform init -backend=false
terraform -chdir=terraform validate
```

See [architecture](docs/architecture.md), [business impact](docs/business-impact.md), [failover](runbooks/failover.md), [failback](runbooks/failback.md) and [exercise evidence](docs/exercise.md).

All times in the scheduling model are synthetic minutes. The SQLite exercise verifies actual local restore behaviour, not Azure recovery performance. No cloud resources are deployed, no live failover is performed and no business continuity certification is claimed.
