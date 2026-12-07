"""Тесты этапа 2: машинный код (тесты из спецификации)."""

import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from assembler import assemble  # noqa: E402
from encoder import decode_at, encode_program  # noqa: E402

SPEC_BYTES = (
    ("load r24, 743", bytes([0xEF, 0xB9, 0x30])),
    ("read r5, r0", bytes([0x43, 0x01])),
    ("write r30, 178, r6", bytes([0x8D, 0x37, 0xB2])),
    ("popcnt r25, r31", bytes([0x62, 0xFE])),
)


class Stage2Test(unittest.TestCase):
    """Проверка кодирования и декодирования."""

    def test_spec_bytes(self):
        """Байты совпадают с примерами спецификации."""
        for text, expected in SPEC_BYTES:
            with self.subTest(text=text):
                self.assertEqual(encode_program(assemble(text)), expected)

    def test_roundtrip(self):
        """Декодирование возвращает исходные поля."""
        for text, _ in SPEC_BYTES:
            name, fields = assemble(text)[0]
            code = encode_program([(name, fields)])
            self.assertEqual(decode_at(code, 0), (name, fields, len(code)))

    def test_example_file(self):
        """Файл examples/spec_tests.asm даёт все байты подряд."""
        path = os.path.join(
            os.path.dirname(__file__), "..", "examples", "spec_tests.asm"
        )
        with open(path, encoding="utf-8") as src:
            code = encode_program(assemble(src.read()))
        self.assertEqual(code, b"".join(b for _, b in SPEC_BYTES))


if __name__ == "__main__":
    unittest.main()
