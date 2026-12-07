"""Интерпретатор УВМ: раздельные память команд и память данных."""

from encoder import decode_at
from isa import DATA_MEMORY_SIZE, REGISTER_COUNT


class VmError(Exception):
    """Ошибка выполнения программы на УВМ."""


class Machine:
    """Состояние УВМ: код (память команд), данные и регистры."""

    def __init__(self, code):
        self.code = bytes(code)
        self.memory = [0] * DATA_MEMORY_SIZE
        self.registers = [0] * REGISTER_COUNT

    def check_address(self, address):
        """Проверить адрес в памяти данных и вернуть его."""
        if address not in range(DATA_MEMORY_SIZE):
            raise VmError(f"адрес {address} вне памяти данных")
        return address

    def op_load(self, fields):
        """load: reg[C] = B."""
        self.registers[fields["C"]] = fields["B"]

    def op_read(self, fields):
        """read: reg[B] = mem[reg[C]]."""
        address = self.check_address(self.registers[fields["C"]])
        self.registers[fields["B"]] = self.memory[address]

    def op_write(self, fields):
        """write: mem[reg[B] + D] = reg[C]."""
        address = self.registers[fields["B"]] + fields["D"]
        self.memory[self.check_address(address)] = self.registers[fields["C"]]

    def op_popcnt(self, fields):
        """popcnt: mem[reg[B]] = число единичных бит в mem[reg[C]]."""
        source = self.check_address(self.registers[fields["C"]])
        target = self.check_address(self.registers[fields["B"]])
        self.memory[target] = bin(self.memory[source]).count("1")

    def execute(self, name, fields):
        """Выполнить одну декодированную команду."""
        handler = getattr(self, f"op_{name}", None)
        if handler is None:
            raise VmError(f"команда '{name}' не реализована")
        handler(fields)

    def run(self):
        """Выполнить всю программу от начала до конца кода."""
        position = 0
        while position < len(self.code):
            name, fields, size = decode_at(self.code, position)
            self.execute(name, fields)
            position += size

    def dump(self, start, end):
        """Вернуть срез памяти данных [start, end] включительно."""
        return self.memory[start:end + 1]
