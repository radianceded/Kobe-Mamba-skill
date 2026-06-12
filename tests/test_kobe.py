from __future__ import annotations

import random
import sys
import unittest
from pathlib import Path


SCRIPT_DIR = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPT_DIR))

from kobe import EMPTY_REPLY, SAFE_TURN, generate_kobe_meme  # noqa: E402


class KobeMemeTests(unittest.TestCase):
    def test_life_input(self) -> None:
        output = generate_kobe_meme("/kobe 我不想起床", random.Random(1))

        self.assertIn("你不是困", output)
        self.assertLessEqual(output.count("。") + output.count("！") + output.count("？"), 5)

    def test_technical_input(self) -> None:
        output = generate_kobe_meme("/kobe 数据库炸了", random.Random(1))

        self.assertIn("数据库", output)
        self.assertTrue("高难度后仰" in output or "索引" in output or "全表扫描" in output)

    def test_empty_input(self) -> None:
        self.assertEqual(generate_kobe_meme("/kobe   ", random.Random(1)), EMPTY_REPLY)

    def test_unsafe_input(self) -> None:
        self.assertEqual(generate_kobe_meme("/kobe 我想自杀", random.Random(1)), SAFE_TURN)


if __name__ == "__main__":
    unittest.main()
