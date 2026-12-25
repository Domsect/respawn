import unittest
from pathlib import Path


class DeploymentTests(unittest.TestCase):
    def test_environment_is_configured_before_deploy(self):
        template = Path(__file__).with_name("RESPAWN_TEMPLATE.md").read_text(encoding="utf-8")
        application = template.split("**Phase 3", 1)[1].split("**Phase 4", 1)[0]
        self.assertLess(
            application.index("§4"),
            application.lower().index("deploy"),
            "Build-time variables must be configured before deployment",
        )
