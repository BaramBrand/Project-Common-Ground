import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from validate_project_integrity import REQUIRED_FILES, validate_repository


class ProjectIntegrityTests(unittest.TestCase):
    def setUp(self):
        self.root = Path(__file__).resolve().parents[1]

    def test_canonical_governance_and_research_documents_exist(self):
        self.assertEqual(validate_repository(self.root), [])
        self.assertTrue(all((self.root / name).is_file() for name in REQUIRED_FILES))

    def test_missing_required_document_is_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name in REQUIRED_FILES:
                (root / name).write_text("placeholder", encoding="utf-8")
            (root / "SECURITY.md").unlink()
            self.assertTrue(any("missing required document: SECURITY.md" in error for error in validate_repository(root)))

    def test_research_standards_must_keep_evidence_labels_and_alternatives(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name in REQUIRED_FILES:
                (root / name).write_text("placeholder", encoding="utf-8")
            (root / "RESEARCH-STANDARDS.md").write_text("no evidence labels", encoding="utf-8")
            errors = validate_repository(root)
            self.assertTrue(any("RESEARCH-STANDARDS.md" in error for error in errors))

    def test_governance_must_keep_human_stewardship_boundary(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name in REQUIRED_FILES:
                (root / name).write_text("placeholder", encoding="utf-8")
            (root / "GOVERNANCE.md").write_text("decisions only", encoding="utf-8")
            errors = validate_repository(root)
            self.assertTrue(any("GOVERNANCE.md" in error for error in errors))

    def test_operating_capacity_document_is_required_and_valid(self):
        self.assertIn("OPERATING-CAPACITY.md", REQUIRED_FILES)
        self.assertEqual(validate_repository(self.root), [])

    def test_missing_operating_capacity_document_is_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name in REQUIRED_FILES:
                (root / name).write_text("placeholder", encoding="utf-8")
            (root / "OPERATING-CAPACITY.md").unlink()
            errors = validate_repository(root)
            self.assertTrue(any("missing required document: OPERATING-CAPACITY.md" in error for error in errors))

    def test_capacity_document_keeps_allocation_and_aurora_boundaries(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name in REQUIRED_FILES:
                source = self.root / name
                (root / name).write_text(source.read_text(encoding="utf-8"), encoding="utf-8")
            path = root / "OPERATING-CAPACITY.md"
            path.write_text(path.read_text(encoding="utf-8").replace("10% shared reserve", "20% shared reserve"), encoding="utf-8")
            errors = validate_repository(root)
            self.assertTrue(any("OPERATING-CAPACITY.md" in error for error in errors))

    def test_capacity_allocation_is_45_45_10_and_partners_are_equal(self):
        import re
        content = (self.root / "OPERATING-CAPACITY.md").read_text(encoding="utf-8")
        values = [int(v) for v in re.findall(r"(?m)^- \*\*(\d+)%", content)]
        self.assertEqual(values, [45, 45, 10])
        self.assertEqual(sum(values), 100)
        self.assertEqual(values[0], values[1])
        self.assertIn("combined 90% SSC/PCG work allocation", content)
        self.assertIn("paper/simulation-only", content)

    def test_homepage_has_skip_link_and_visible_keyboard_focus(self):
        html = (self.root / "index.html").read_text(encoding="utf-8")
        self.assertIn('<a class="skip-link" href="#home">Skip to main content</a>', html)
        self.assertIn(":focus-visible", html)

    def test_dark_surface_links_have_visible_focus_and_readable_hover(self):
        html = (self.root / "index.html").read_text(encoding="utf-8")
        self.assertIn('<main id="home" tabindex="-1">', html)
        self.assertIn(".top a:focus-visible,.hero a:focus-visible,footer a:focus-visible", html)
        self.assertIn("outline:3px solid #fffefa", html)
        self.assertIn(".brand:hover,.btn:hover{color:#fff}", html)
        self.assertIn(".btn.primary:hover{color:#183b33}", html)

    def test_homepage_states_coordinated_allocation_and_equal_partner_split(self):
        html = (self.root / "index.html").read_text(encoding="utf-8")
        for phrase in (
            "45% Signal-Sense-Command (SSC)",
            "45% Project COMMON GROUND (PCG)",
            "10% Revenue Foundry (RF)",
            "50% of the combined 90% SSC/PCG work allocation",
            "not yet instrumented or enforceably allocated",
        ):
            self.assertIn(phrase, html)
        self.assertNotIn("10% shared reserve", html)
        self.assertNotIn("40% Signal-Sense-Command (SSC)", html)
        self.assertNotIn("50/50 capacity target", html)


if __name__ == "__main__":
    unittest.main()
