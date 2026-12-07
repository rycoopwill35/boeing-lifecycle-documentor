"""Exercise the traceability issues seen in generated drafts."""

from importlib.resources import files
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from boeing_lifecycle_documentor.specification import check_specification


EXAMPLE = files("boeing_lifecycle_documentor").joinpath(
    "resources", "examples", "xen", "arm64", "ticks-to-ns.md"
)
TEMPLATES = files("boeing_lifecycle_documentor").joinpath("resources", "templates")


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

    def check_bundle(self, *, wrong_file: bool = False, missing_section: bool = False) -> list[str]:
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            output = root / "Test_Specifications"
            output.mkdir()
            for suffix in ("hlr.req.md", "llr.req.md"):
                text = TEMPLATES.joinpath(suffix).read_text(encoding="utf-8")
                (output / f"feature.{suffix}").write_text(text, encoding="utf-8")

            test = TEMPLATES.joinpath("tc.md").read_text(encoding="utf-8")
            heading = "### TC-FEATURE-001"
            starts_at = test.index(heading)
            llr_test = test[starts_at:].replace("TC-FEATURE-001", "TC-FEATURE-002")
            llr_test = llr_test.replace(
                "[HLR-FEATURE-001](feature.hlr.req.md#hlr-feature-001--observable-capability)",
                "[LLR-FEATURE-001](./feature.llr.req.md#llr-feature-001--implementation-behavior)",
            )
            llr_test = llr_test.replace(
                "**Assumptions:** [Relevant configuration and state]",
                "**Assumptions:**\n\n- The fixture can initialize the component.",
            )
            if wrong_file:
                llr_test = llr_test.replace("feature.llr.req.md#", "feature.hlr.req.md#")
            if missing_section:
                llr_test = llr_test.replace("#### Output partitions", "#### Outputs")
            (output / "feature.tc.md").write_text(test + "\n" + llr_test, encoding="utf-8")
            return check_specification(root, Path("Test_Specifications/feature.tc.md"))

    def test_accepts_cross_file_links_to_both_requirement_levels(self):
        self.assertEqual(self.check_bundle(), [])

    def test_flags_wrong_target_file_and_missing_partition_section(self):
        issues = self.check_bundle(wrong_file=True, missing_section=True)
        self.assertEqual(len(issues), 3)
        self.assertIn("TC-FEATURE-002: missing Output partitions section.", issues)
        self.assertTrue(any(issue.startswith("TC-FEATURE-002: Requirement") for issue in issues))
        self.assertIn("LLR-FEATURE-001: no test case links to this requirement.", issues)
