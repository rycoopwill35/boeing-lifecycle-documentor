"""Check traceability in a feature bundle or a legacy combined draft."""

from dataclasses import dataclass, field
from pathlib import Path
import re


HEADING = re.compile(r"^### ((?:HLR|LLR|TC)-[A-Z0-9]+(?:-[A-Z0-9]+)+) — (.+)$")
FIELD = re.compile(r"^\*\*([^:*]+):\*\*\s*(.*)$")
LINK = re.compile(r"\[([A-Z0-9-]+)\]\(([^#\s)]*)#([^\s)]+)\)")
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
TEST_SECTIONS = ("Summary", "Input partitions", "Output partitions", "Sub-cases")
TEST_FIELDS = (
    "Status", "Purpose", "Method", "Assumptions", "Constraints",
    "Coverage rationale", "Preconditions", "Pass/fail criteria",
)


@dataclass
class Entry:
    path: Path
    title: str
    fields: dict[str, list[str]] = field(default_factory=dict)
    sections: set[str] = field(default_factory=set)

    @property
    def anchor(self) -> str:
        return re.sub(r"[^\w -]", "", self.title.lower()).replace(" ", "-")


def _read_entries(path: Path, expected: str | None, entries: dict[str, Entry], issues: list[str]) -> None:
    current: Entry | None = None
    fence: str | None = None
    pending_field: str | None = None
    for line in path.read_text(encoding="utf-8").splitlines():
        delimiter = FENCE.match(line)
        if fence:
            if delimiter and delimiter[1].startswith(fence) and not delimiter[2].strip():
                fence = None
            continue
        if delimiter:
            pending_field = None
            fence = delimiter[1]
            continue
        heading = HEADING.fullmatch(line)
        if heading:
            pending_field = None
            identifier, title = heading.groups()
            current = Entry(path, f"{identifier} — {title.strip()}")
            if expected and not identifier.startswith(f"{expected}-"):
                issues.append(f"{path.name}: unexpected {identifier} in a {expected} file.")
            if identifier in entries:
                issues.append(f"{identifier}: duplicate ID")
            else:
                entries[identifier] = current
        elif re.match(r"^#{1,3}\s", line):
            pending_field = None
            current = None
        elif current and line.startswith("#### "):
            pending_field = None
            current.sections.add(line[5:].strip())
        elif current and (match := FIELD.match(line)):
            label, value = match.groups()
            value = value.strip()
            current.fields.setdefault(label, []).append(value)
            pending_field = None
            if not value and label not in ("Parent HLR", "Requirement"):
                pending_field = label
        elif pending_field and current and line.strip():
            # A field such as Assumptions can be followed by a Markdown list.
            if line.startswith(("- ", "* ", "+ ", "  ", "\t")):
                current.fields[pending_field][-1] = line.strip()
            pending_field = None


def check_specification(repository: Path, specification: Path) -> list[str]:
    root = repository.expanduser().resolve(strict=True)
    if specification.is_absolute():
        raise ValueError("specification must be a path relative to the repository")
    suffix = ".tc.md"
    split = specification.name.endswith(suffix)
    basename = specification.name.removesuffix(suffix)
    sources = [(specification, None)]
    if split:
        sources = [
            (specification.with_name(f"{basename}.hlr.req.md"), "HLR"),
            (specification.with_name(f"{basename}.llr.req.md"), "LLR"),
            (specification, "TC"),
        ]

    issues: list[str] = []
    entries: dict[str, Entry] = {}
    for source, expected in sources:
        path = (root / source).resolve()
        if not path.is_relative_to(root):
            raise ValueError("specifications and companion files must stay inside the repository")
        if not path.is_file():
            issues.append(f"{source}: missing specification file.")
            continue
        _read_entries(path, expected, entries, issues)

    hlrs = {key for key in entries if key.startswith("HLR-")}
    llrs = {key for key in entries if key.startswith("LLR-")}
    tests = {key for key in entries if key.startswith("TC-")}
    for label, group in (("HLR", hlrs), ("LLR", llrs), ("test case", tests)):
        if not group:
            issues.append(f"No {label} entries using the installed template headings.")

    def link_target(identifier: str, label: str, targets: set[str]) -> str | None:
        entry = entries[identifier]
        values = entry.fields.get(label, [])
        match = LINK.fullmatch(values[0]) if len(values) == 1 else None
        if match and match[1] in targets:
            target = entries[match[1]]
            link_path = (entry.path.parent / match[2]).resolve() if match[2] else entry.path
            if target.path == link_path and target.anchor == match[3]:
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
        entry = entries[identifier]
        if split:
            for section in TEST_SECTIONS:
                if section not in entry.sections:
                    issues.append(f"{identifier}: missing {section} section.")
            for label in TEST_FIELDS:
                values = entry.fields.get(label, [])
                if len(values) != 1 or not values[0]:
                    issues.append(f"{identifier}: needs one {label} field.")
        target = link_target(identifier, "Requirement", requirements)
        if target:
            covered.add(target)
    for identifier in sorted(requirements - covered):
        issues.append(f"{identifier}: no test case links to this requirement.")

    return issues
