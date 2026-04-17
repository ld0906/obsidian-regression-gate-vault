# Note Model

Use only the fields that answer real questions later. Do not add metadata for decoration.

## 1. Release Gate Notes

Suggested file name:

- `RG {release} {module-or-scope}.md`

Suggested properties:

```yaml
type: release_gate
release: 2026.04.17-payment
scope: payment-refund
risk_level: P0
status: in_review
owner: test-payment
linked_modules:
  - "[[支付模块风险卡]]"
linked_incidents:
  - "[[退款重复回调事故]]"
```

Sections to keep:

- Change summary
- Gate focus
- Linked risks and incidents
- Check actions
- Release decision
- Follow-up

## 2. Module Risk Notes

Suggested file name:

- `MR {module}.md`

Suggested properties:

```yaml
type: module_risk
module: payment
risk_level: P0
status: active
owner: qa-payment
critical_paths:
  - refund
  - callback
```

Sections to keep:

- Why this module is risky
- Critical paths
- Known weak signals
- Linked incidents
- Required check actions
- Recent changes

## 3. Incident Review Notes

Suggested file name:

- `IR {incident-title}.md`

Suggested properties:

```yaml
type: incident_review
incident_date: 2026-04-12
module: payment
severity: P1
status: reviewed
owner: qa-payment
```

Sections to keep:

- What happened
- Root cause
- Why testing missed it
- What future gates must verify
- Linked module risks
- Linked release gates

## 4. Check Action Notes

Suggested file name:

- `CA {action-name}.md`

Suggested properties:

```yaml
type: check_action
module: payment
priority: high
status: active
owner: qa-payment
```

Sections to keep:

- Goal
- Preconditions
- Steps
- Pass / fail signal
- Related incidents
- Related modules

## Linking Rules

- Every release gate note should link to at least 1 module risk note.
- Every escaped-defect incident should link to at least 1 module risk note.
- If a release gate exists because of a historical incident, link both directions.
- If a check appears in 2 or more releases, extract it into a check action note.

## Update Rules

- New release: create or update gate note, do not copy old notes blindly.
- New incident: create review note, then patch the related module risk note.
- New release decision: write it back into the gate note the same day.
- Deprecated checks: mark `status: retired` instead of deleting immediately.

## What To Avoid

- giant one-note release logs
- generic meeting notes mixed into gate notes
- unlinked screenshots with no conclusion
- more than 8 top-level properties on day one
- duplicate notes for the same module under slightly different names

