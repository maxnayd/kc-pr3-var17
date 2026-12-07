"""Кодирование команд УВМ в машинный код и обратно."""

from isa import BY_MNEMONIC, BY_OPCODE, OPCODE_BITS

BYTE_BITS = 8
BYTE_MASK = (1 << BYTE_BITS) - 1
OPCODE_MASK = (1 << OPCODE_BITS) - 1


def encode(mnemonic, fields):
    """Упаковать поля команды в байты (порядок little-endian)."""
    spec = BY_MNEMONIC[mnemonic]
    value = 0
    for field in spec.fields:
        value |= fields[field.name] << field.low
    return value.to_bytes(spec.size, "little")


def encode_program(program):
    """Закодировать всю программу в одну последовательность байт."""
    return b"".join(encode(name, fields) for name, fields in program)


def decode_at(code, position):
    """Декодировать команду с позиции; вернуть (имя, поля, размер)."""
    opcode = code[position] & OPCODE_MASK
    spec = BY_OPCODE.get(opcode)
    if spec is None:
        raise ValueError(f"неизвестный код операции {opcode} в {position}")
    chunk = code[position:position + spec.size]
    if len(chunk) != spec.size:
        raise ValueError(f"обрезанная команда в позиции {position}")
    value = int.from_bytes(chunk, "little")
    fields = {}
    for field in spec.fields:
        width = field.high - field.low + 1
        fields[field.name] = (value >> field.low) & ((1 << width) - 1)
    return spec.mnemonic, fields, spec.size


def format_bytes(data):
    """Вернуть строку вида '0xEF, 0xB9, 0x30'."""
    return ", ".join(f"0x{byte:02X}" for byte in data)
