# Exercise evidence

Run the regional-outage example with two parallel slots. Expected network and identity recovery finish at minutes 15 and 10; database finishes at 50; application at 70; reporting at 80. Reporting breaches its 60-minute RPO because its recovery point is 75 minutes old. Overall objectives are therefore not met despite completion of all tasks.

The local SQLite lab creates two transactions, takes a consistent backup using the SQLite backup API, commits a third transaction and restores to a new file. SHA-256 verifies copy integrity against the recorded digest, SQLite integrity_check verifies structural integrity, and expected rows establish a minimal business acceptance check. The third transaction is intentionally absent. The digest is held in process memory; this is not protection against an attacker who can modify both backup and digest.

Record exercise date, scenario revision, observed results, exceptions, owner and remediation due date in real exercises. Do not present synthetic timings as measured cloud recovery performance.
