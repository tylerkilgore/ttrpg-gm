import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

GM = Path(__file__).resolve().parent.parent / "scripts" / "gm.py"


class GmTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name).resolve()
        self.vault = self.dir / "vault"
        self.env = {**os.environ, "GM_CONFIG": str(self.dir / "config.json")}
        self.env.pop("GM_VAULT", None)
        self.gm("new-vault", self.vault)

    def tearDown(self):
        self.tmp.cleanup()

    def gm(self, *args, ok=True, cwd=None):
        r = subprocess.run([sys.executable, str(GM), *map(str, args)], capture_output=True, text=True, env=self.env, cwd=cwd or self.dir)
        self.assertEqual(r.returncode == 0, ok, r.stdout + r.stderr)
        return r.stdout + r.stderr

    def test_campaign(self):
        self.gm("new-campaign", "Dead Signal", "--system", "Mothership", "--vault", self.vault)
        c = self.vault / "Campaigns" / "Dead Signal"
        info = json.loads(self.gm("where", cwd=c / "NPCs"))
        self.assertEqual(info["vault"], str(self.vault))
        self.assertEqual([(x["name"], x["system"], x["status"]) for x in info["campaigns"]], [("Dead Signal", "Mothership", "planning")])
        self.assertIn("[[Campaigns/Dead Signal/Home|Dead Signal]]", (self.vault / "Home.md").read_text())
        self.gm("new-campaign", "Second", "--system", "Knave: 2e", "--vault", self.vault)
        self.assertEqual(json.loads(self.gm("where", "--vault", self.vault))["campaigns"][1]["system"], "Knave: 2e")
        (c / "NPCs" / "Vex.md").write_text("---\ntype: npc\nstatus: draft\nrole: pilot\n---\n# Vex\n")
        self.gm("reindex", "dead signal", "--vault", self.vault)
        self.assertIn("- [[Vex]] (draft, pilot)", (c / "Home.md").read_text())
        self.assertIn("[[Campaigns/Dead Signal/_inbox/Inbox|Inbox]]", (c / "Home.md").read_text())
        self.assertIn("`Dead Signal S01`", (c / "CLAUDE.md").read_text())

    def test_never_overwrites(self):
        self.gm("new-campaign", "One", "--system", "X", "--vault", self.vault)
        self.gm("new-campaign", "one", "--system", "X", "--vault", self.vault, ok=False)
        self.gm("new-vault", self.vault, ok=False)
        for bad in ("../evil", "_x", "a/b", "a[b]", ".."):
            self.gm("new-campaign", bad, "--system", "X", "--vault", self.vault, ok=False)
        home = self.vault / "Campaigns" / "One" / "Home.md"
        home.write_text("# My own page\n")
        self.gm("reindex", "One", "--vault", self.vault, ok=False)
        self.assertEqual(home.read_text(), "# My own page\n")

    def test_settings_keep_existing(self):
        app = self.vault / ".obsidian" / "app.json"
        app.write_text('{"newFileFolderPath": "mine"}')
        self.gm("obsidian", "--vault", self.vault)
        self.assertEqual(json.loads(app.read_text())["newFileFolderPath"], "mine")
        self.gm("obsidian", "--git-sync", "--vault", self.vault, ok=False)  # no remote

    def test_remembered_vault(self):
        self.assertIsNone(json.loads(self.gm("where"))["vault"])
        self.gm("use", self.vault)
        self.assertEqual(json.loads(self.gm("where"))["vault"], str(self.vault))


if __name__ == "__main__":
    unittest.main()
