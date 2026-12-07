# Risk Catalog

Pick only items relevant to the spec under analysis. For each risk state: severity (Cao/Trung bình/Thấp), impact on the estimate, and a clarifying question if needed.

## Always check

With a BRD/PRD: check the matching sections first (see `brd-prd-input.md`), ask only what the source does not answer. "Cần thêm" contracts in BRD section 9 are integration risks.

- Is the tech stack decided or to be proposed?
- Team size, seniority, hard or soft deadline?
- Who uses the system (internal or external customers)? User scale, record count, concurrency?
- Where is the data's source of truth; which side wins on conflict?
- Is there legacy data to migrate?
- Does the spec have open-ended phrases ("và các tính năng khác", "tương tự app X")?

## Auth & permissions

- Simple login or SSO; permissions by role/environment/object?
- Audit trail for sensitive actions?

## Integrations

- APIs without docs, without sandbox/test environment, changing without notice.
- Rate limits, per-call cost, third-party SLA.
- Customer-side dependencies (access grants, sample data, response time).

## Real-time / collaboration

- Is it in the MVP? How many concurrent users?
- Conflict resolution, reconnect, fallback; infrastructure cost.

## Data & files / config (only when the spec handles files or config)

- Encoding (UTF-8 vs UTF-16), BOM, trailing whitespace, line endings.
- Naming conventions and case sensitivity across environments.
- File write permissions on production servers.
- Conflicts between file system and database.

## UI / devices

- Responsive or native mobile? Supported browsers/devices?
- Accessibility, multi-language, RTL.

## Compliance & security

- Personal data, GDPR/PDPA, data residency.
- Pentest, audit, certification requirements.

## AI / ML

- Model quality cannot be estimated like regular dev: needs a PoC phase, training data, acceptance criteria.
- Inference cost and latency.

## Infrastructure & operations

- Number of environments, CI/CD, monitoring, backup.
- Production infrastructure (k8s, CDN, load balancer) is usually outside the estimate unless stated.
