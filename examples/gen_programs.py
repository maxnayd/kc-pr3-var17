"""Генератор развёрнутых (без циклов) программ на ассемблере УВМ."""

import os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC_BASE = 100
DST_BASE = 200


def store_value(address, value):
    """Строки, записывающие константу value в память по адресу."""
    return [
        f"load r1, {value}",
        f"load r0, {address}",
        "write r0, 0, r1",
    ]


def copy_cell(src, dst):
    """Строки, копирующие ячейку src в ячейку dst."""
    return [
        f"load r2, {src}",
        "read r3, r2",
        f"load r4, {dst}",
        "write r4, 0, r3",
    ]


def copy_program(values):
    """Программа: заполнить массив и скопировать его по другому адресу."""
    lines = []
    for index, value in enumerate(values):
        lines += store_value(SRC_BASE + index, value)
    for index in range(len(values)):
        lines += copy_cell(SRC_BASE + index, DST_BASE + index)
    return lines


def write_asm(name, lines):
    """Сохранить программу в examples/<name>.asm."""
    with open(os.path.join(HERE, name), "w", encoding="utf-8") as out:
        out.write("\n".join(lines) + "\n")


def main():
    """Сгенерировать все примеры."""
    write_asm("copy_array.asm", copy_program([11, 22, 33, 44, 55]))


if __name__ == "__main__":
    main()
