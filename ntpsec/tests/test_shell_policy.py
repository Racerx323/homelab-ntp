"""Check shell variable scoping throughout ntpsec."""
from pathlib import Path
import re
import unittest


class ShellPolicy(unittest.TestCase):
    def test_shell_readonly_local_collision_policy(self):
        for path in Path(__file__).resolve().parents[1].rglob("*.sh"):
            source = path.read_text()
            readonly = set(re.findall(r"\breadonly\s+(?:-[a-zA-Z]+\s+)?([a-zA-Z_][a-zA-Z0-9_]*)", source))
            local = set(re.findall(r"\blocal\s+(?:-[a-zA-Z]+\s+)?([a-zA-Z_][a-zA-Z0-9_]*)", source))
            self.assertFalse(readonly & local, str(path))


if __name__ == "__main__":
    unittest.main()
