# Static Red-flag Probes (P1–P8)

Original definitions are in section 5.1 of [criteria-v3.md](criteria-v3.md). The agent cannot click through, so it reads code for **signals** that the feature defends against each trap. Results are signals, not a replacement for humans running the real probes.

## Choosing probes

1. Classify the feature into one or more types from the mapping table (section 5.1). With several types, take the union of probes.
2. P1–P3 always run for features that write data (create, edit, delete, approve, pay).
3. Non-applicable probes get N/A with a one-line reason.

## Result per probe (values stay in Vietnamese)

| Result | When |
|---|---|
| Có xử lý | A clear defense mechanism is visible in code, with `file:line` |
| Không thấy xử lý | The related flow was fully read and no mechanism found → record a finding |
| Không kết luận được | The mechanism may live where the agent cannot read (gateway, middleware outside the repo, DB config) → add to Việc cần người kiểm |
| N/A | The probe does not apply to this feature type |

Every "Có xử lý" and "Không thấy xử lý" probe also goes into Việc cần người kiểm for a real run (section 5.1: probe results must be recorded).

## Signals to look for

### P1 — Double-submit
- **Có xử lý**: idempotency key / request id checked for duplicates; unique constraint on the business key; state checked before transition (`WHERE status = 'pending'`) in the same transaction; client submit button disabled **plus** server-side blocking.
- **Không thấy xử lý**: record created/money deducted on receipt without duplicate check; only the client button is disabled.
- **Suggested severity**: Critical for money/transactions, Major for regular data.

### P2 — Privilege escalation via URL/API (IDOR)
- **Có xử lý**: record fetched by id **with** owner/unit/tenant condition; policy/guard checks permission per record; returns 403/404 when not permitted.
- **Không thấy xử lý**: `findById(id)` returned directly; only authentication checked, not per-record permission; sequential ids exposed in URLs without checks.
- **Suggested severity**: Blocker if other users' data can be read/written.

### P3 — Interruption midway
- **Có xử lý**: write steps in one transaction or with compensation (saga, rollback); later steps re-read current state instead of trusting stale client data; draft state separate from official state.
- **Không thấy xử lý**: writes to several tables without a transaction; a "Continue" step uses stale client data without re-reading.

### P4 — Boundary & special data
- **Có xử lý**: value ranges (0, negative, huge) validated per BRD; length limits; parameterized queries/ORM; encoding on render; Unicode-capable collation/encoding.
- **Không thấy xử lý**: string-concatenated SQL; raw HTML rendered from user data; numeric types not blocking negatives when the BRD forbids them; string columns without Unicode support.

### P5 — Deleting/editing data used elsewhere
- **Có xử lý**: foreign keys with explicit behavior (restrict/cascade per BRD); references checked before delete; soft delete with queries filtering deleted records.
- **Không thấy xử lý**: hard delete without reference check; soft delete but other queries still return deleted records.

### P6 — Timezone & date formats
- **Có xử lý**: stored in UTC (or a timezone-aware type) and converted on display; dates parsed with a fixed format; "today/end of month" computed in the business timezone.
- **Không thấy xử lý**: server time used for business cutoffs; date strings parsed without a format; comparisons mixing timezones.

### P7 — Session/token expiry
- **Có xử lý**: tokens expire; refresh or a clear 401 handled by the client; logout revokes the token server-side when the BRD requires; in-progress work not lost when re-login is needed.
- **Không thấy xử lý**: non-expiring tokens; 401 swallowed; logout only clears the client while the BRD requires revocation.

### P8 — Concurrency
- **Có xử lý**: optimistic locking (version/rowversion, ETag) or pessimistic locking (`SELECT ... FOR UPDATE`); conditional updates; conflicts reported to the user.
- **Không thấy xử lý**: read then overwrite the whole record without version check; balances incremented/decremented from previously read values.
- **Suggested severity**: Critical for inventory, balances, reservations.

## Recording in the report

The report's Probes table: one row per feature, columns P1–P8 with the results above. Each "Không thấy xử lý" cell has a matching finding (type Bug, code Pxx in the BR/AC column).
