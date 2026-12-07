"""Тесты этапа 1: ассемблер -> поля команд (тесты из спецификации)."""

import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from assembler import AsmError, assemble  # noqa: E402

SPEC_CASES = (
    ("load r24, 743", {"A": 47, "B": 743, "C": 24}),
    ("read r5, r0", {"A": 3, "B": 5, "C": 0}),
    ("write r30, 178, r6", {"A": 13, "B": 30, "C": 6, "D": 178}),
    ("popcnt r25, r31", {"A": 34, "B": 25, "C": 31}),
)


class Stage1Test(unittest.TestCase):
    """Проверка промежуточного представления."""

    def test_spec_examples(self):
        """Каждая команда даёт поля из спецификации."""
        for text, expected in SPEC_CASES:
            with self.subTest(text=text):
                self.assertEqual(assemble(text)[0][1], expected)

    def test_comments_and_blank_lines(self):
        """Комментарии и пустые строки пропускаются."""
        self.assertEqual(len(assemble("; x\n\nread r1, r2 ; y\n")), 1)

    def test_errors(self):
        """Некорректные программы вызывают AsmError."""
        for bad in ("nop", "load r1", "load r99, 1", "load r1, 5000"):
            with self.subTest(bad=bad):
                with self.assertRaises(AsmError):
                    assemble(bad)


if __name__ == "__main__":
    unittest.main()
