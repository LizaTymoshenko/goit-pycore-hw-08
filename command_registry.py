from __future__ import annotations
from collections import UserDict
from dataclasses import dataclass
from typing import Literal
from functools import wraps

from adress_book import AddressBook
from exceptions import CommandFormatError

# decorator
def input_error(func):
    @wraps(func)
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except (ValueError, IndexError, KeyError) as e:
            return str(e)

    return inner


@dataclass(frozen=True)
class Command:
    name: str
    params: str
    handler: callable
    cmd_type: Literal['contacts', 'base', 'help']
    description: str = ''

    @input_error
    def execute(self, args, book: AddressBook, registry: CommandRegistry):
        try:
            if self.cmd_type == 'contacts':
                return self.handler(args, book)
            elif self.cmd_type == 'help':
                return self.handler(registry)
            elif self.cmd_type == 'base':
                return self.handler()
        except CommandFormatError:
            return f"Correct format: {self.name} {self.params}"

class CommandRegistry(UserDict):
    def show_all_commands(self):
        return '\n'.join([f'{command.name} {command.params}: {command.description}' for command in self.data.values()])

    def find_command(self, cmd: str) -> Command|None:
        return self.data.get(cmd)

    def add_command(self, command: Command):
        if command.name not in self.data.keys():
            self.data[command.name] = command









