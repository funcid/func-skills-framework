#!/usr/bin/env python3
"""Install func-skills-framework skills into the local Cursor skills directory."""

from __future__ import annotations

import argparse
import os
import shutil
import sys
from pathlib import Path

SKIP_DIRS = {"_template"}


def repo_root() -> Path:
    return Path(__file__).resolve().parent


def default_target() -> Path:
    override = os.environ.get("FUNC_SKILLS_TARGET")
    if override:
        return Path(override).expanduser().resolve()
    return (Path.home() / ".cursor" / "skills").resolve()


def iter_skills(skills_dir: Path) -> list[Path]:
    if not skills_dir.is_dir():
        return []
    return sorted(
        p
        for p in skills_dir.iterdir()
        if p.is_dir() and p.name not in SKIP_DIRS and not p.name.startswith(".")
    )


def link_or_copy(src: Path, dest: Path, force: bool) -> str:
    if dest.exists() or dest.is_symlink():
        if not force:
            return "exists"
        if dest.is_dir() and not dest.is_symlink():
            shutil.rmtree(dest)
        else:
            dest.unlink()

    try:
        dest.symlink_to(src, target_is_directory=True)
        return "symlink"
    except OSError as exc:
        shutil.copytree(src, dest)
        return f"copy (symlink failed: {exc})"


def install(target: Path, force: bool) -> int:
    skills_dir = repo_root() / "skills"
    skills = iter_skills(skills_dir)
    target.mkdir(parents=True, exist_ok=True)
    print(f"Target: {target}")
    if not skills:
        print("  (no skills yet — add folders under skills/ and re-run)")
        return 0

    for skill in skills:
        skill_md = skill / "SKILL.md"
        if not skill_md.is_file():
            print(f"  skip {skill.name}: missing SKILL.md")
            continue
        dest = target / skill.name
        mode = link_or_copy(skill.resolve(), dest, force=force)
        print(f"  {skill.name}: {mode} -> {dest}")

    return 0


def check(target: Path) -> int:
    skills_dir = repo_root() / "skills"
    skills = iter_skills(skills_dir)
    print(f"Target: {target}")
    if not skills:
        print("  (no skills yet — nothing to check)")
        return 0

    ok = True
    for skill in skills:
        dest = target / skill.name
        skill_md = dest / "SKILL.md"
        if skill_md.is_file():
            kind = "symlink" if dest.is_symlink() else "present"
            print(f"  OK  {skill.name} ({kind})")
        else:
            ok = False
            print(f"  MISSING  {skill.name} -> expected {dest}")

    return 0 if ok else 1


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Install personal agent skills for Cursor (macOS/Windows/Linux)."
    )
    parser.add_argument(
        "--target",
        type=Path,
        default=None,
        help="Cursor skills directory (default: ~/.cursor/skills or FUNC_SKILLS_TARGET)",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Replace existing skill entries in the target",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Verify skills are visible in the target without installing",
    )
    args = parser.parse_args()
    target = (args.target or default_target()).expanduser().resolve()

    if args.check:
        return check(target)
    return install(target, force=args.force)


if __name__ == "__main__":
    sys.exit(main())
