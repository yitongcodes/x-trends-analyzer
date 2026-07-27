import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GUIDES = (
    "SKILL.md",
    "README.md",
    "QUICKSTART.md",
    "API_CONFIG.md",
    "X-TRENDS-ANALYZER-SHARE.md",
)
ACTOR_URLS = (
    "https://apify.com/xquik/x-tweet-scraper",
    "https://apify.com/xquik/x-follower-scraper",
)
NOTICE = (
    "Xquik is an independent third-party service. Not affiliated with X Corp. "
    '"Twitter" and "X" are trademarks of X Corp.'
)


class SkillContractTest(unittest.TestCase):
    def test_guides_publish_both_xquik_actor_links(self) -> None:
        for guide in GUIDES:
            content = (ROOT / guide).read_text(encoding="utf-8")
            with self.subTest(guide=guide):
                for actor_url in ACTOR_URLS:
                    self.assertIn(actor_url, content)

    def test_actor_examples_use_current_ids_and_bounded_inputs(self) -> None:
        content = "\n".join(
            (ROOT / guide).read_text(encoding="utf-8")
            for guide in ("SKILL.md", "API_CONFIG.md")
        )

        self.assertIn("xquik~x-tweet-scraper", content)
        self.assertIn("xquik~x-follower-scraper", content)
        self.assertIn('"maxItems": 25', content)
        self.assertIn('"maxItemsPerTarget": 5', content)
        self.assertIn('"maxItemsPerTarget": 25', content)
        self.assertIn("| jq -r '.data.inputSchema'", content)
        self.assertIn("paid-run approval gate", content)

    def test_examples_keep_tokens_out_of_urls(self) -> None:
        markdown = "\n".join(
            path.read_text(encoding="utf-8") for path in ROOT.glob("*.md")
        )

        self.assertNotIn("?token=", markdown)
        self.assertNotIn("YOUR_APIFY_TOKEN", markdown)
        self.assertNotIn("YOUR_TOKEN", markdown)
        self.assertIn("Authorization: Bearer ${APIFY_TOKEN}", markdown)

    def test_public_guides_include_independence_notice(self) -> None:
        public_files = (*GUIDES, "dashboard-template-example.html")

        for public_file in public_files:
            content = (ROOT / public_file).read_text(encoding="utf-8")
            with self.subTest(public_file=public_file):
                self.assertIn(NOTICE, content)


if __name__ == "__main__":
    unittest.main()
