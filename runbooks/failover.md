# Regional failover runbook

1. Declare incident, record disruption time, appoint incident commander and obtain authorised failover decision.
2. Establish outage scope and replication lag. Prevent concurrent writes using fencing or verified primary isolation. Do not promote an uncertain secondary merely because the primary is unreachable.
3. Verify secondary network, DNS, identity, key access and capacity. Confirm recovery point and backup integrity.
4. Recover database, reconcile transactions and verify application compatibility. Restore applications in dependency order.
5. Execute synthetic business transactions and record actual RTO/RPO. Escalate breaches for explicit business acceptance.
6. Switch traffic using the approved routing mechanism only after acceptance. Monitor errors, latency and data consistency; retain incident evidence.

This is a procedural reference, not an executable Azure failover command sequence. The simulator does not change DNS, promote replicas or authorise cutover.
