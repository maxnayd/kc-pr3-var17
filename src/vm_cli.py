"""Командная строка интерпретатора УВМ."""

import argparse
import json
import sys

from interpreter import Machine, VmError


def parse_range(text):
    """Разобрать диапазон 'начало:конец' (включительно)."""
    start_text, _, end_text = text.partition(":")
    try:
        start, end = int(start_text), int(end_text)
    except ValueError:
        raise argparse.ArgumentTypeError("формат диапазона: START:END")
    if start > end:
        raise argparse.ArgumentTypeError("START не может быть больше END")
    return start, end


def build_parser():
    """Создать разборщик аргументов командной строки."""
    parser = argparse.ArgumentParser(description="Интерпретатор УВМ (вар. 17)")
    parser.add_argument("binary", help="бинарный файл программы")
    parser.add_argument("dump", help="файл для дампа памяти (JSON)")
    parser.add_argument(
        "--range", dest="mem_range", type=parse_range, required=True,
        help="диапазон адресов дампа START:END (включительно)",
    )
    return parser


def main(argv=None):
    """Точка входа: выполнить программу и сохранить дамп памяти."""
    args = build_parser().parse_args(argv)
    start, end = args.mem_range
    try:
        with open(args.binary, "rb") as src:
            machine = Machine(src.read())
        machine.run()
        values = machine.dump(start, end)
    except (VmError, ValueError, OSError) as err:
        print(f"Ошибка: {err}", file=sys.stderr)
        return 1
    result = {"start": start, "end": end, "memory": values}
    with open(args.dump, "w", encoding="utf-8") as out:
        json.dump(result, out, ensure_ascii=False)
    print(f"Дамп [{start}..{end}] сохранён в {args.dump}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
