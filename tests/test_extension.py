import json
from pathlib import Path
import unittest
from urllib.parse import parse_qs, urlsplit
import re

ROOT = Path(__file__).resolve().parents[1]

class ExtensionTests(unittest.TestCase):
    def test_scoped_pinned_service(self):
        manifest = json.loads((ROOT / "qwen-extension.json").read_text())
        self.assertEqual(manifest["displayName"], 'MiniMax H3')
        self.assertEqual(set(manifest["mcpServers"]), {'minimax'})
        server = manifest["mcpServers"]['minimax']
        self.assertEqual(server["command"], "uvx")
        self.assertRegex(server["args"][0], r"^mcp-minimax==[0-9]+(?:\.[0-9]+)+$")
        self.assertEqual(server["env"], {"ACEDATACLOUD_API_TOKEN": "${ACEDATACLOUD_MINIMAX_TOKEN}"})
        self.assertEqual(len(server["includeTools"]), len(set(server["includeTools"])))
        self.assertTrue(all(tool.startswith('minimax_') for tool in server["includeTools"]))
        self.assertIn('minimax_list_models', server["includeTools"])
        self.assertIn('minimax_get_task', server["includeTools"])
        self.assertNotIn("trust", server)
        self.assertNotIn("settings", manifest)

    def test_guides_and_artwork(self):
        self.assertTrue((ROOT / "assets/icon.png").read_bytes().startswith(b"\x89PNG"))
        command = ROOT / "commands" / 'minimax-h3-guide.md'
        self.assertIn('minimax_list_models', command.read_text())
        for path in ("README.md", "readme/README_zh_Hans.md", "QWEN.md"):
            text = (ROOT / path).read_text()
            self.assertIn('ACEDATACLOUD_MINIMAX_TOKEN' if "README" in path else 'minimax_get_task', text)
            source = "github" if "README" in path else "qwen-code"
            urls = re.findall(r"\]\((https://platform[.]acedata[.]cloud/[^)]+)\)", text)
            self.assertTrue(urls)
            for url in urls:
                self.assertEqual(parse_qs(urlsplit(url).query), {"utm_source": [source], "utm_medium": ["referral"], "utm_campaign": ["evergreen"]})

if __name__ == "__main__":
    unittest.main()
