"""Тесты этапов 4 и 5: popcnt и поэлементная обработка вектора."""

import os
import sys
import unittest

ROOT = os.path.join(os.path.dirname(__file__), "..")
sys.path.insert(0, os.path.join(ROOT, "src"))

from assembler import assemble  # noqa: E402
from encoder import encode_program  # noqa: E402
from interpreter import Machine  # noqa: E402

VECTOR_LENGTH = 9
SRC_BASE = 100
DST_BASE = 200
VECTORS = {
    "vector_1.asm": [0, 1, 2, 3, 4, 5, 6, 7, 8],
    "vector_2.asm": [1, 3, 7, 15, 31, 63, 127, 255, 511],
    "vector_3.asm": [2047, 1365, 682, 1024, 100, 200, 300, 400, 500],
}


def run_file(name):
    """Выполнить examples/<name> и вернуть Machine."""
    with open(os.path.join(ROOT, "examples", name), encoding="utf-8") as f:
        machine = Machine(encode_program(assemble(f.read())))
    machine.run()
    return machine


class PopcntTest(unittest.TestCase):
    """Проверка команды popcnt."""

    def test_demo(self):
        """Результаты демонстрационной программы."""
        machine = run_file("popcnt_demo.asm")
        self.assertEqual(machine.dump(200, 204), [0, 1, 8, 10, 11])

    def test_vectors(self):
        """Каждый элемент результата равен popcnt исходного."""
        for name, values in VECTORS.items():
            with self.subTest(name=name):
                machine = run_file(name)
                expected = [bin(v).count("1") for v in values]
                self.assertEqual(len(values), VECTOR_LENGTH)
                self.assertEqual(
                    machine.dump(DST_BASE, DST_BASE + VECTOR_LENGTH - 1),
                    expected)
                self.assertEqual(
                    machine.dump(SRC_BASE, SRC_BASE + VECTOR_LENGTH - 1),
                    values)


if __name__ == "__main__":
    unittest.main()
