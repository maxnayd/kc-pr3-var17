"""Командная строка ассемблера УВМ."""

import argparse
import sys

from assembler import AsmError, assemble
from encoder import encode_program, format_bytes


def build_parser():
    """Создать разборщик аргументов командной строки."""
    parser = argparse.ArgumentParser(description="Ассемблер УВМ (вар. 17)")
    parser.add_argument("source", help="путь к исходному файлу (.asm)")
    parser.add_argument("output", help="путь к двоичному файлу-результату")
    parser.add_argument(
        "--test", action="store_true", help="режим тестирования"
    )
    return parser


def main(argv=None):
    """Точка входа: ассемблировать файл."""
    args = build_parser().parse_args(argv)
    try:
        with open(args.source, encoding="utf-8") as src:
            program = assemble(src.read())
        code = encode_program(program)
        with open(args.output, "wb") as out:
            out.write(code)
    except (AsmError, OSError) as err:
        print(f"Ошибка: {err}", file=sys.stderr)
        return 1
    print(f"Размер двоичного файла: {len(code)} байт")
    if args.test:
        print(format_bytes(code))
    return 0


if __name__ == "__main__":
    sys.exit(main())
