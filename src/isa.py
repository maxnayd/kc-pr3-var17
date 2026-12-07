"""Описание архитектуры команд учебной виртуальной машины (вариант 17)."""

from collections import namedtuple

OPCODE_BITS = 6
REGISTER_COUNT = 32
DATA_MEMORY_SIZE = 4096

# Поле команды: имя, младший бит, старший бит (включительно).
Field = namedtuple("Field", "name low high")

# Описание команды: мнемоника, код A, размер в байтах, поля,
# порядок операндов в тексте ассемблера и их вид (reg/imm).
Spec = namedtuple("Spec", "mnemonic opcode size fields operands")

SPECS = (
    Spec(
        "load", 47, 3,
        (Field("A", 0, 5), Field("B", 6, 16), Field("C", 17, 21)),
        (("C", "reg"), ("B", "imm")),
    ),
    Spec(
        "read", 3, 2,
        (Field("A", 0, 5), Field("B", 6, 10), Field("C", 11, 15)),
        (("B", "reg"), ("C", "reg")),
    ),
    Spec(
        "write", 13, 3,
        (Field("A", 0, 5), Field("B", 6, 10), Field("C", 11, 15),
         Field("D", 16, 23)),
        (("B", "reg"), ("D", "imm"), ("C", "reg")),
    ),
    Spec(
        "popcnt", 34, 2,
        (Field("A", 0, 5), Field("B", 6, 10), Field("C", 11, 15)),
        (("B", "reg"), ("C", "reg")),
    ),
)

BY_MNEMONIC = {spec.mnemonic: spec for spec in SPECS}
BY_OPCODE = {spec.opcode: spec for spec in SPECS}


def field_width(field):
    """Вернуть ширину поля в битах."""
    return field.high - field.low + 1


def field_max(field):
    """Вернуть максимальное значение, помещающееся в поле."""
    return (1 << field_width(field)) - 1
