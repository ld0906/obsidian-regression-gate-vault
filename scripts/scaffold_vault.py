#!/usr/bin/env python3
from __future__ import annotations

import argparse
from pathlib import Path
import shutil
import textwrap


HOME_INDEX = textwrap.dedent(
    """\
    # Regression Gate Vault

    ## What This Vault Is For

    This vault stores reusable regression gate knowledge:

    - release gate notes
    - module risk notes
    - incident review notes
    - reusable check action notes

    ## Quick Entry

    - [[release-log]]
    - [[../10 Release Gates]]
    - [[../20 Module Risks]]
    - [[../30 Incident Reviews]]
    - [[../40 Check Actions]]

    ## Operating Rule

    Do not let release decisions live only in chat. Write them back into the gate notes.
    """
)


RELEASE_LOG = textwrap.dedent(
    """\
    # Release Log

    | Date | Release | Scope | Gate Note | Status |
    | --- | --- | --- | --- | --- |
    """
)


AGENTS_MD = textwrap.dedent(
    """\
    # AGENTS

    This vault is maintained as an operational regression-gate library.

    Rules:

    - Prefer updating existing notes over creating duplicates.
    - Keep the note types limited to release gate, module risk, incident review, and check action.
    - Every release decision must be written back into a gate note.
    - If a check is repeated across releases, extract it into a check action note.
    - Keep properties stable and minimal.
    """
)


def copy_templates(skill_dir: Path, vault_dir: Path) -> None:
    source = skill_dir / "assets" / "templates"
    target = vault_dir / "90 Templates"
    for template in source.glob("*.md"):
        shutil.copy2(template, target / template.name)


def write_text(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        path.write_text(content, encoding="utf-8")


def scaffold(vault_dir: Path, skill_dir: Path) -> None:
    dirs = [
        "00 Home",
        "10 Release Gates",
        "20 Module Risks",
        "30 Incident Reviews",
        "40 Check Actions",
        "90 Templates",
    ]
    for rel in dirs:
        (vault_dir / rel).mkdir(parents=True, exist_ok=True)

    write_text(vault_dir / "00 Home" / "index.md", HOME_INDEX)
    write_text(vault_dir / "00 Home" / "release-log.md", RELEASE_LOG)
    write_text(vault_dir / "AGENTS.md", AGENTS_MD)
    copy_templates(skill_dir, vault_dir)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Scaffold an Obsidian vault for regression gate knowledge."
    )
    parser.add_argument("--vault", required=True, help="Target vault directory")
    args = parser.parse_args()

    skill_dir = Path(__file__).resolve().parents[1]
    vault_dir = Path(args.vault).expanduser().resolve()
    vault_dir.mkdir(parents=True, exist_ok=True)
    scaffold(vault_dir, skill_dir)
    print(f"Scaffolded vault at: {vault_dir}")


if __name__ == "__main__":
    main()
