"""Ассемблер УВМ: текст -> промежуточное представление."""

import re

from isa import BY_MNEMONIC, field_max

REGISTER_RE = re.compile(r"^r(\d+)$", re.IGNORECASE)
COMMENT_MARK = ";"
MIN_VALUE = 0


class AsmError(Exception):
    """Ошибка разбора программы на языке ассемблера."""


def parse_register(token, line_no):
    """Разобрать операнд вида rN и вернуть номер регистра."""
    match = REGISTER_RE.match(token)
    if not match:
        raise AsmError(f"строка {line_no}: ожидался регистр, а не '{token}'")
    return int(match.group(1))


def parse_immediate(token, line_no):
    """Разобрать целое число (десятичное или 0x...)."""
    try:
        return int(token, 0)
    except ValueError:
        raise AsmError(f"строка {line_no}: '{token}' не число") from None


def check_range(spec, name, value, line_no):
    """Проверить, что значение помещается в поле команды."""
    field = next(f for f in spec.fields if f.name == name)
    if value < MIN_VALUE or value > field_max(field):
        raise AsmError(
            f"строка {line_no}: значение {value} вне диапазона "
            f"поля {name} (0..{field_max(field)})"
        )


def parse_line(text, line_no):
    """Разобрать одну непустую строку в словарь полей команды."""
    mnemonic, _, rest = text.partition(" ")
    spec = BY_MNEMONIC.get(mnemonic.lower())
    if spec is None:
        raise AsmError(f"строка {line_no}: неизвестная команда '{mnemonic}'")
    tokens = [t.strip() for t in rest.split(",") if t.strip()]
    if len(tokens) != len(spec.operands):
        raise AsmError(
            f"строка {line_no}: '{spec.mnemonic}' требует "
            f"{len(spec.operands)} операнда(ов), получено {len(tokens)}"
        )
    fields = {"A": spec.opcode}
    for (name, kind), token in zip(spec.operands, tokens):
        parser = parse_register if kind == "reg" else parse_immediate
        fields[name] = parser(token, line_no)
        check_range(spec, name, fields[name], line_no)
    return spec.mnemonic, {f.name: fields[f.name] for f in spec.fields}


def assemble(source):
    """Преобразовать текст программы в список (мнемоника, поля)."""
    program = []
    for line_no, raw in enumerate(source.splitlines(), start=1):
        text = raw.split(COMMENT_MARK, 1)[0].strip()
        if text:
            program.append(parse_line(text, line_no))
    return program


def format_fields(fields):
    """Вернуть строку вида 'A=47, B=743, C=24'."""
    return ", ".join(f"{name}={value}" for name, value in fields.items())
