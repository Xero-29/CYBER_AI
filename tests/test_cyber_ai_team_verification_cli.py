"""Prueba el paso de opciones progresivas desde la CLI principal."""
import sys
import unittest
from types import SimpleNamespace
from unittest.mock import patch

import cyber_ai


class TestCyberAITeamVerificationCLI(unittest.TestCase):
    def test_verify_each_stage_is_forwarded_to_orchestrator(self):
        with patch.object(
            sys, "argv",
            ["cyber_ai.py", "--team", "objetivo", "--verify-each-stage"],
        ), patch.object(
            cyber_ai.subprocess, "run", return_value=SimpleNamespace(returncode=0)
        ) as run:
            result = cyber_ai.main()

        self.assertEqual(result, 0)
        command = run.call_args.args[0]
        self.assertIn("--verify-each-stage", command)
        self.assertIn("--supervise-objectives", command)


if __name__ == "__main__":
    unittest.main()
