"""Тесты этапа 3: память, load/read/write, копирование массива."""

import json
import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.join(os.path.dirname(__file__), "..")
sys.path.insert(0, os.path.join(ROOT, "src"))

from assembler import assemble  # noqa: E402
from encoder import encode_program  # noqa: E402
from interpreter import Machine, VmError  # noqa: E402


def run_text(text):
    """Ассемблировать и выполнить программу, вернуть Machine."""
    machine = Machine(encode_program(assemble(text)))
    machine.run()
    return machine


class Stage3Test(unittest.TestCase):
    """Проверка интерпретатора."""

    def test_load(self):
        """load кладёт константу в регистр."""
        self.assertEqual(run_text("load r24, 743").registers[24], 743)

    def test_write_read(self):
        """write с смещением, затем read."""
        machine = run_text(
            "load r1, 7\nload r2, 10\nwrite r2, 5, r1\n"
            "load r3, 15\nread r4, r3"
        )
        self.assertEqual(machine.memory[15], 7)
        self.assertEqual(machine.registers[4], 7)

    def test_bad_address(self):
        """Выход за память данных — ошибка."""
        with self.assertRaises(VmError):
            run_text("load r1, 2047\nwrite r1, 255, r1\nwrite r1, 255, r1")

    def test_copy_array_cli(self):
        """Программа копирования через оба CLI."""
        src = os.path.join(ROOT, "examples", "copy_array.asm")
        with tempfile.TemporaryDirectory() as tmp:
            binary = os.path.join(tmp, "p.bin")
            dump = os.path.join(tmp, "d.json")
            subprocess.run(
                [sys.executable, os.path.join(ROOT, "src", "asm_cli.py"),
                 src, binary], check=True, capture_output=True)
            subprocess.run(
                [sys.executable, os.path.join(ROOT, "src", "vm_cli.py"),
                 binary, dump, "--range", "100:104"],
                check=True, capture_output=True)
            with open(dump, encoding="utf-8") as handle:
                first = json.load(handle)["memory"]
            subprocess.run(
                [sys.executable, os.path.join(ROOT, "src", "vm_cli.py"),
                 binary, dump, "--range", "200:204"],
                check=True, capture_output=True)
            with open(dump, encoding="utf-8") as handle:
                second = json.load(handle)["memory"]
        self.assertEqual(first, [11, 22, 33, 44, 55])
        self.assertEqual(second, first)


if __name__ == "__main__":
    unittest.main()
