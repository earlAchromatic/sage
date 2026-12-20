"""Run with python -m unittest discover -s tests in an OpenHands SDK environment."""

import re
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from openhands.sdk import AgentContext
from openhands.sdk.agent.acp_skills import render_skill_catalog, write_skill_files
from openhands.sdk.llm import Message, TextContent
from openhands.sdk.skills import Skill


class SageTests(unittest.TestCase):
    def setUp(self):
        # Use the installed name even when the checkout has a different name.
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.package = self.root / "sage"
        self.package.symlink_to(Path(__file__).resolve().parents[1], target_is_directory=True)
        self.skill = Skill.load(self.package / "SKILL.md")

    def test_reviewer_triggers(self):
        for request in (
            "use sage", "Please review with SAGE!", "SAGE re-review",
            "Sage debrief", "Please $sage",
        ):
            with self.subTest(request=request):
                self.assertTrue(self.skill.match_trigger(request))

    def test_unrelated_prompts(self):
        for request in (
            "sage", "message", "usage", "sage green", "sausage", "use SageMaker",
            "review my PR", "update the Sage review list", "Sage queue", "use HELM",
            "CSS review", "Reviewable", "Sage review status",
        ):
            with self.subTest(request=request):
                self.assertIsNone(self.skill.match_trigger(request))

    def test_one_time_injection_and_acp_catalog(self):
        context = AgentContext(skills=[self.skill])
        message = Message(role="user", content=[TextContent(text="use sage")])
        suffix, active = context.get_user_message_suffix(message, skip_skill_names=[])
        self.assertEqual(active, ["sage"])
        self.assertIn(self.skill.source, suffix.text)
        self.assertIn(self.skill.content, suffix.text)
        self.assertIsNone(context.get_user_message_suffix(message, skip_skill_names=active))

        locations = write_skill_files(self.root / "acp/skills", [self.skill])
        catalog = render_skill_catalog([self.skill], locations)
        self.assertIn(str(locations["sage"]), catalog)
        self.assertNotIn(self.skill.content, catalog)
        self.assertEqual(Skill.load(locations["sage"]).content.strip(), self.skill.content.strip())
        for guide in self.package.glob("references/*.md"):
            with self.subTest(guide=guide.name):
                self.assertNotIn(guide.read_text().strip(), suffix.text)

    def test_installed_references(self):
        source = Path(self.skill.source).parent
        guides = set((source / "references").glob("*.md"))
        links = set(re.findall(r"\]\((references/[^)]+)\)", self.skill.content))
        self.assertTrue(links)
        self.assertEqual({source / link for link in links}, guides)
        self.assertEqual({Path(p).name for p in self.skill.resources.references},
                         {guide.name for guide in guides})
        for path in [source / "SKILL.md", *guides]:
            for target in re.findall(r"\]\(([^)]+)\)", path.read_text()):
                if "://" not in target:
                    with self.subTest(source=path.name, target=target):
                        self.assertTrue((path.parent / target).is_file())
