import importlib.util
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parent.parent / "scripts" / "check_skills.py"
SPEC = importlib.util.spec_from_file_location("check_skills", SCRIPT)
checker = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(checker)
# Fixtures follow the checker's inventory so the two lists cannot drift.
NAMES = checker.SKILLS


def skill_text(name):
    return (f"---\nname: {name}\ndescription: 'Use when it''s useful.'\n---\n"
            "# Skill\n\n## When to use\nUse this skill.\n\n"
            "## Procedure\nDo the work.\n\n## Boundaries\nStay within scope.\n\n"
            "## Result\nReport the outcome.\n")


class CheckSkillsTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        for name in NAMES:
            path = self.skill(name)
            path.parent.mkdir(parents=True)
            path.write_text(skill_text(name), encoding="utf-8")
        rows = "\n".join(
            f"| [{name}](skills/{name}/SKILL.md) | Description |"
            for name in sorted(NAMES)
        )
        (self.root / "README.md").write_text(
            f"# Repository\n\n## Skills\n\n| Skill | Use |\n| --- | --- |\n{rows}\n",
            encoding="utf-8",
        )

    def skill(self, name="show-me-the-receipts"):
        return self.root / "skills" / name / "SKILL.md"

    def change_skill(self, before, after, name="show-me-the-receipts"):
        path = self.skill(name)
        text = path.read_text(encoding="utf-8")
        self.assertIn(before, text)
        path.write_text(text.replace(before, after), encoding="utf-8")

    def assert_error(self, substring):
        errors = checker.validate(self.root)
        self.assertTrue(any(substring in error for error in errors), errors)

    def test_success(self):
        self.assertEqual(checker.validate(self.root), [])

    def test_missing_skill_directory(self):
        self.skill().unlink()
        self.skill().parent.rmdir()
        self.assert_error("skills/show-me-the-receipts: missing skill directory")

    def test_missing_skill_file(self):
        self.skill().unlink()
        self.assert_error("skills/show-me-the-receipts/SKILL.md: cannot read file")

    def test_extra_skill_directory(self):
        (self.root / "skills" / "extra").mkdir()
        self.assert_error("skills/extra: unexpected skill directory")

    def test_name_mismatch(self):
        self.change_skill("name: show-me-the-receipts", "name: wrong")
        self.assert_error("name must be show-me-the-receipts")

    def test_duplicate_key(self):
        self.change_skill("name: show-me-the-receipts", "name: show-me-the-receipts\nname: show-me-the-receipts")
        self.assert_error("duplicate frontmatter key: name")

    def test_empty_description(self):
        self.change_skill("description: 'Use when it''s useful.'", 'description: ""')
        self.assert_error("description must be nonempty")

    def test_single_line_double_quoted_description(self):
        self.change_skill("description: 'Use when it''s useful.'", 'description: "Use: this skill"')
        self.assertEqual(checker.validate(self.root), [])

    def test_malformed_frontmatter(self):
        for replacement in ("description: |\n  multiline", "description: 'unclosed", "description missing colon"):
            with self.subTest(replacement=replacement):
                self.skill().write_text(skill_text("show-me-the-receipts").replace(
                    "description: 'Use when it''s useful.'", replacement), encoding="utf-8")
                self.assert_error("frontmatter" if "colon" in replacement else "malformed")

    def test_missing_delimiter(self):
        self.change_skill("---\n# Skill", "# Skill")
        self.assert_error("missing frontmatter closing delimiter")

    def test_empty_file(self):
        self.skill().write_text(" \n", encoding="utf-8")
        self.assert_error("empty file")

    def test_missing_heading(self):
        self.change_skill("## Procedure", "## Instructions")
        self.assert_error("missing ## Procedure section")

    def test_empty_heading(self):
        self.change_skill("## Procedure\nDo the work.", "## Procedure\n")
        self.assert_error("empty ## Procedure section")

    def test_section_with_only_code_is_nonempty(self):
        self.change_skill("Do the work.", "```sh\necho done\n```")
        self.assertEqual(checker.validate(self.root), [])
        self.change_skill("```sh\necho done\n```", "`echo done`")
        self.assertEqual(checker.validate(self.root), [])

    def test_duplicate_heading(self):
        self.change_skill("## Result", "## Procedure\nDo more.\n\n## Result")
        self.assert_error("duplicate ## Procedure section")

    def test_broken_relative_link(self):
        self.change_skill("Do the work.", "Do the work. [Guide](missing.md)")
        self.assert_error("broken link: missing.md")

    def test_reference_link_definition(self):
        self.change_skill("Do the work.", "[Guide][guide]\n\n[guide]: missing.md")
        self.assert_error("broken link: missing.md")
        (self.skill().parent / "missing.md").write_text("Guide", encoding="utf-8")
        self.assertEqual(checker.validate(self.root), [])

    def test_existing_relative_links_and_fragment(self):
        (self.skill().parent / "guide file.md").write_text("Guide", encoding="utf-8")
        self.change_skill("Do the work.", "[Guide](guide%20file.md#details) and [section](#result).")
        self.assertEqual(checker.validate(self.root), [])

    def test_external_links(self):
        self.change_skill("Do the work.", "[Web](https://example.com/missing) [Mail](mailto:a@example.com)")
        self.assertEqual(checker.validate(self.root), [])

    def test_fenced_examples_templates_and_inline_code_are_ignored(self):
        self.change_skill("Do the work.",
                          "Do the work.\n```md\n[example](missing.md)\n## Result\n```\n"
                          "~~~md\n[example](missing2.md)\n~~~\n"
                          "`[example](missing3.md)` [template](<skill-name>/SKILL.md)\n"
                          "[template](skills/{name}/SKILL.md)")
        self.assertEqual(checker.validate(self.root), [])

    def test_readme_broken_link(self):
        path = self.root / "README.md"
        path.write_text(path.read_text(encoding="utf-8") + "\n[Broken](missing.md)\n", encoding="utf-8")
        self.assert_error("README.md: broken link: missing.md")

    def test_docs_broken_link(self):
        path = self.root / "docs" / "nested" / "compatibility.md"
        path.parent.mkdir(parents=True)
        path.write_text("[Guide](missing.md)\n", encoding="utf-8")
        self.assert_error("docs/nested/compatibility.md: broken link: missing.md")

    def test_skill_supporting_markdown_broken_link(self):
        path = self.skill().parent / "references" / "guide.md"
        path.parent.mkdir()
        path.write_text("[Other](missing.md)\n", encoding="utf-8")
        self.assert_error("skills/show-me-the-receipts/references/guide.md: broken link: missing.md")

    def test_supporting_markdown_decode_error(self):
        path = self.root / "docs" / "bad.md"
        path.parent.mkdir()
        path.write_bytes(b"\xff")
        self.assert_error("docs/bad.md: cannot read file")

    def test_supporting_markdown_read_error(self):
        path = self.root / "docs" / "bad.md"
        path.parent.mkdir()
        path.symlink_to("missing.md")
        self.assert_error("docs/bad.md: cannot read file")

    def test_skill_file_is_not_checked_twice(self):
        self.change_skill("Do the work.", "[Bad](missing.md)")
        errors = checker.validate(self.root)
        self.assertEqual(sum("broken link: missing.md" in error for error in errors), 1, errors)

    def test_supporting_markdown_symlink_outside(self):
        with tempfile.TemporaryDirectory() as outside:
            outside_path = Path(outside)
            (outside_path / "external.md").write_text("[bad](missing.md)", encoding="utf-8")
            docs = self.root / "docs"
            docs.mkdir()
            (docs / "external.md").symlink_to(outside_path / "external.md")
            (self.skill().parent / "references").symlink_to(outside_path, target_is_directory=True)
            errors = checker.validate(self.root)
            self.assertTrue(any("docs/external.md: path escapes repository" in e for e in errors), errors)
            self.assertTrue(any("skills/show-me-the-receipts/references: path escapes repository" in e for e in errors), errors)
            self.assertFalse(any("broken link: missing.md" in e for e in errors), errors)

    def test_readme_table_missing_or_duplicate(self):
        path = self.root / "README.md"
        original = path.read_text(encoding="utf-8")
        row = "| [show-me-the-receipts](skills/show-me-the-receipts/SKILL.md) | Description |"
        for modified, count in ((original.replace(row, ""), 0), (original + row + "\n", 2)):
            with self.subTest(count=count):
                path.write_text(modified, encoding="utf-8")
                self.assert_error(f"skills/show-me-the-receipts/SKILL.md once (found {count})")

    def test_readme_missing_skills_section(self):
        path = self.root / "README.md"
        path.write_text("# Repository\n\nNo table here.\n", encoding="utf-8")
        self.assert_error("README.md: missing ## Skills section")

    def test_readme_table_unexpected_reference(self):
        path = self.root / "README.md"
        text = path.read_text(encoding="utf-8")
        path.write_text(text + "| [extra](skills/extra/SKILL.md) | Description |\n", encoding="utf-8")
        self.assert_error("README.md: unexpected skills table reference: skills/extra/SKILL.md")

    def test_link_escape(self):
        self.change_skill("Do the work.", "[Outside](../../../outside.md)")
        self.assert_error("link escapes repository")

    def test_symlink_escape(self):
        with tempfile.TemporaryDirectory() as outside:
            target = Path(outside) / "external.md"
            target.write_text("outside", encoding="utf-8")
            (self.skill().parent / "link.md").symlink_to(target)
            self.change_skill("Do the work.", "[Outside](link.md)")
            self.assert_error("link escapes repository")

    def test_cli_explicit_root_success_and_failure(self):
        result = subprocess.run([sys.executable, str(SCRIPT), str(self.root)],
                                cwd=self.root, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("passed", result.stdout)
        self.skill().unlink()
        result = subprocess.run([sys.executable, str(SCRIPT), str(self.root)],
                                cwd=self.root, capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("skills/show-me-the-receipts/SKILL.md", result.stderr)

    def test_cli_default_root_is_script_parent_not_cwd(self):
        script = self.root / "scripts" / "check_skills.py"
        script.parent.mkdir()
        script.write_text(SCRIPT.read_text(encoding="utf-8"), encoding="utf-8")
        with tempfile.TemporaryDirectory() as cwd:
            result = subprocess.run([sys.executable, str(script)], cwd=cwd, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("passed", result.stdout)


if __name__ == "__main__":
    unittest.main()
