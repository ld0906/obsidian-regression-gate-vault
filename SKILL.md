---
name: obsidian-regression-gate-vault
description: Build and maintain an Obsidian vault for regression gate knowledge, release check records, module risk cards, incident reviews, and reusable test actions. Use this skill when the user wants to create or evolve an Obsidian-based regression gate library, turn release gate materials into reusable assets, maintain gate notes across versions, or structure testing knowledge around release decisions, incidents, and module risks.
---

# Obsidian Regression Gate Vault

Use this skill when the user wants a durable Obsidian workflow for regression gate materials instead of one-off checklists.

The target outcome is a vault where each release decision can link to:

- a release gate card
- one or more module risk cards
- one or more incident review cards
- one or more reusable check action cards

## When To Use

Use this skill when the user asks to:

- create an Obsidian vault for regression gate management
- maintain release gate notes in Obsidian
- turn regression checklists into reusable assets
- build a test knowledge base around module risks and incidents
- update gate cards after a release decision
- scaffold templates for release gates, incidents, and check actions

## Core Model

Keep the vault centered on 4 note types:

- `release gate`: one note per release or release train
- `module risk`: one note per risky module or business domain
- `incident review`: one note per incident or escaped defect
- `check action`: one note per reusable verification action

Read [references/note-model.md](./references/note-model.md) when you need field rules, naming rules, or update rules.

## Workflow

### 1. Scaffold

If the user has no vault yet, scaffold one with:

```bash
python3 ~/.codex/skills/obsidian-regression-gate-vault/scripts/scaffold_vault.py \
  --vault <target-dir>
```

This creates a lean vault layout and copies the bundled note templates.

### 2. Add Or Update Release Gate Notes

When the user asks to add or maintain a release gate note:

1. find whether a gate note for the release already exists
2. update the existing note instead of creating duplicates
3. ensure it links to the relevant module risk cards
4. ensure it links to related incident review cards
5. write the release decision back into the gate note
6. keep the gate note short and decision-oriented

### 3. Add Or Update Module Risk Notes

A module risk note should capture:

- why the module is risky
- what changed recently
- what incidents matter
- what actions must be rechecked

When a release adds a new risk, update the module card first, then link it from the release gate note.

### 4. Add Or Update Incident Reviews

Incident reviews are not separate archives. They should feed the gate library.

For each incident review:

1. record root cause and missed signals
2. state what future regression gate should check
3. link back to the module risk card
4. link forward from relevant release gate notes

### 5. Add Or Update Check Actions

Check action notes should describe a reusable verification step, not a one-time meeting note.

Each action note should answer:

- what to verify
- where to verify it
- what signal means pass or fail
- what incidents or modules require this check

## Writing Rules

- Use Markdown only.
- Prefer updating existing notes over creating similar notes.
- Keep properties stable and minimal.
- Write links explicitly. Do not assume backlinks are enough.
- Do not store release conclusions only in chat logs; write them back into the gate note.
- Do not turn the vault into a generic “second brain”. Keep it operational.

## Recommended Vault Shape

Use this layout unless the user already has a stable structure:

```text
<vault>/
├── 00 Home/
│   ├── index.md
│   └── release-log.md
├── 10 Release Gates/
├── 20 Module Risks/
├── 30 Incident Reviews/
├── 40 Check Actions/
├── 90 Templates/
└── AGENTS.md
```

## Maintenance Rules

- Each new release should create or update one gate note.
- Each new escaped bug should create or update one incident review note.
- Each release conclusion should be written back into the corresponding gate note.
- Each module risk note should accumulate durable risks, not temporary chatter.
- If a check action repeats across releases, extract it into its own note.

## References

- For fields, naming, and update rules: [references/note-model.md](./references/note-model.md)
- For the actual note skeletons copied into the vault: `assets/templates/`

