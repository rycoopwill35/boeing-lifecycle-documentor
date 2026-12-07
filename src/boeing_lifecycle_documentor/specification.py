"""Check links in a draft written with the installed Markdown template."""

from dataclasses import dataclass, field
from pathlib import Path
import re


HEADING = re.compile(r"^### ((?:HLR|LLR|TC)-[A-Z0-9]+(?:-[A-Z0-9]+)+) — (.+)$")
FIELD = re.compile(r"^\*\*(Parent HLR|Requirement|Derivation):\*\*\s*(.*)$")
LINK = re.compile(r"\[([A-Z0-9-]+)\]\(#([^\s)]+)\)")
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")


@dataclass
class Entry:
    title: str
    fields: dict[str, list[str]] = field(default_factory=dict)

    @property
    def anchor(self) -> str:
        return re.sub(r"[^\w -]", "", self.title.lower()).replace(" ", "-")


def check_specification(repository: Path, specification: Path) -> list[str]:
    root = repository.expanduser().resolve(strict=True)
    path = (root / specification).resolve(strict=True)
    if specification.is_absolute() or not path.is_relative_to(root):
        raise ValueError("specification must be a path relative to the repository")

    issues: list[str] = []
    entries: dict[str, Entry] = {}
    current: Entry | None = None
    fence: str | None = None
    for line in path.read_text(encoding="utf-8").splitlines():
        delimiter = FENCE.match(line)
        if fence:
            if delimiter and delimiter[1].startswith(fence) and not delimiter[2].strip():
                fence = None
            continue
        if delimiter:
            fence = delimiter[1]
            continue
        heading = HEADING.fullmatch(line)
        if heading:
            identifier, title = heading.groups()
            current = Entry(f"{identifier} — {title}")
            if identifier in entries:
                issues.append(f"{identifier}: duplicate ID")
            else:
                entries[identifier] = current
        elif re.match(r"^#{1,6}\s", line):
            current = None
        elif current and (match := FIELD.match(line)):
            label, value = match.groups()
            current.fields.setdefault(label, []).append(value.strip())

    hlrs = {key for key in entries if key.startswith("HLR-")}
    llrs = {key for key in entries if key.startswith("LLR-")}
    tests = {key for key in entries if key.startswith("TC-")}
    for label, group in (("HLR", hlrs), ("LLR", llrs), ("test case", tests)):
        if not group:
            issues.append(f"No {label} entries using the installed template headings.")

    def link_target(identifier: str, label: str, targets: set[str]) -> str | None:
        values = entries[identifier].fields.get(label, [])
        match = LINK.fullmatch(values[0]) if len(values) == 1 else None
        if match and match[1] in targets and entries[match[1]].anchor == match[2]:
            return match[1]
        issues.append(f"{identifier}: {label} must link to exactly one existing, matching heading.")
        return None

    def check_derivation(identifier: str) -> None:
        justification = entries[identifier].fields.get("Derivation", [])
        if len(justification) != 1 or not justification[0]:
            issues.append(f"{identifier}: needs one Derivation field with justification.")

    for identifier in sorted(hlrs):
        check_derivation(identifier)
    for identifier in sorted(llrs):
        fields = entries[identifier].fields
        if fields.get("Parent HLR") == ["Derived"]:
            check_derivation(identifier)
        else:
            link_target(identifier, "Parent HLR", hlrs)

    requirements = hlrs | llrs
    covered = set()
    for identifier in sorted(tests):
        target = link_target(identifier, "Requirement", requirements)
        if target:
            covered.add(target)
    for identifier in sorted(requirements - covered):
        issues.append(f"{identifier}: no test case links to this requirement.")

    return issues
