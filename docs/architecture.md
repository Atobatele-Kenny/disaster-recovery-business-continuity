# Recovery architecture

The reference assumes a primary Azure region and a separately prepared secondary region. Network addressing, DNS, identity, keys, application images and configuration must be recoverable independently of the failed region. A warm standby reduces provisioning time but increases recurring cost; a cold standby trades cost for recovery time. Select the pattern per business service.

The Terraform example models read-access geo-redundant storage with versioning and soft delete. Geo-replication is asynchronous and uses the Azure-selected paired region. It is not a guaranteed RPO or independent immutable backup. Deletion, compromise and corruption may propagate. Production requires isolated backup administration, immutable retention where appropriate, separate restore credentials and tested private connectivity. No private endpoint or backup vault is provisioned by this root.

For VM workloads evaluate Azure Site Recovery replication and recovery plans; for SQL evaluate failover groups or backup-based recovery depending on service tier and workload requirements. Neither is deployed here. The scheduler represents reviewed recovery durations, not service guarantees. A single bounded worker pool and earliest-RTO-first heuristic simplify the model; it is not an optimal scheduler or a model of actual parallel Azure operations.
