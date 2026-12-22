# Business impact and recovery objectives

RTO is elapsed time from the defined disruption start until usable service is restored. RPO is the maximum acceptable age of the recovered data relative to the disruption. The example starts at incident time zero and includes only modelled recovery tasks; detection, decision and validation delays must be included in estimates for a real exercise.

| Service | RTO minutes | RPO minutes | Acceptance |
|---|---:|---:|---|
| Network | 30 | 0 | Routes and DNS validated |
| Identity | 30 | 0 | Authentication succeeds |
| Database | 60 | 15 | Integrity and transaction checks |
| Application | 90 | 0 | Synthetic business transaction |
| Reporting | 120 | 60 | Reconciled reporting data |

Zero RPO for stateless components represents no modelled mutable data loss, not synchronous replication. The reporting scenario deliberately breaches its RPO. Recovery completion is not the same as objective compliance. A breach requires business-owner acceptance before traffic cutover, not automatic approval from this scheduler. Manual workarounds, communications, supplier dependencies and staffing belong in the broader continuity plan.
