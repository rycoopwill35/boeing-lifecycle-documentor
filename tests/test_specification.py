"""Exercise the traceability issues seen in generated drafts."""

from importlib.resources import files
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from boeing_lifecycle_documentor.specification import check_specification


EXAMPLE = files("boeing_lifecycle_documentor").joinpath(
    "resources", "examples", "xen", "arm64", "ticks-to-ns.md"
)


class SpecificationTests(unittest.TestCase):
    def check_draft(self, content: str) -> list[str]:
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            draft = Path("draft.md")
            (root / draft).write_text(content, encoding="utf-8")
            return check_specification(root, draft)

    def test_example_has_complete_traceability(self):
        self.assertEqual(self.check_draft(EXAMPLE.read_text(encoding="utf-8")), [])

    def test_rejects_multi_requirement_and_non_requirement_test_links(self):
        example = EXAMPLE.read_text(encoding="utf-8")
        hlr_link = "[HLR-XEN-ARM-TIME-001](#hlr-xen-arm-time-001--express-elapsed-ticks-in-nanoseconds)"
        llr_link = "[LLR-XEN-ARM-TIME-001](#llr-xen-arm-time-001--apply-the-configured-timer-frequency)"
        content = example.replace(
            f"**Requirement:** {hlr_link}", f"**Requirement:** {hlr_link}, {llr_link}"
        ).replace(f"**Requirement:** {llr_link}", "**Requirement:** [GAP-003](#gap-003)")

        issues = self.check_draft(content)
        self.assertEqual(len(issues), 4)
        self.assertTrue(any("TC-XEN-ARM-TIME-001: Requirement" in issue for issue in issues))
        self.assertTrue(any("TC-XEN-ARM-TIME-002: Requirement" in issue for issue in issues))
        self.assertEqual(sum("no test case" in issue for issue in issues), 2)
