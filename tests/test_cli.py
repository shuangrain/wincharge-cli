"""WinCharge CLI 公開介面測試。"""

from __future__ import annotations

import subprocess
import sys
import unittest
from pathlib import Path

from wincharge.wincharge_cli import build_parser

REPO_ROOT = Path(__file__).resolve().parent.parent


class TestWinChargeCLI(unittest.TestCase):
    """驗證 CLI 參數解析器與命令列說明輸出。"""

    def test_parser_description_excludes_pep723(self) -> None:
        parser = build_parser()
        self.assertEqual(parser.description, "WinCharge 充電樁 CLI 控制工具")
        self.assertNotIn("PEP 723", parser.format_help())

    def test_root_cli_help_runs_cleanly_without_pep723(self) -> None:
        result = subprocess.run(
            [sys.executable, str(REPO_ROOT / "wincharge_cli.py"), "--help"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(result.returncode, 0, msg=result.stderr)
        self.assertIn("WinCharge 充電樁 CLI 控制工具", result.stdout)
        self.assertNotIn("PEP 723", result.stdout)
        self.assertIn("{start,status,stop,history}", result.stdout)


if __name__ == "__main__":
    unittest.main()
