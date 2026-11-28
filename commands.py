from assistant import (
    add_contact, change_contact, show_phone, show_all,
    add_birthday, show_birthday, birthdays, close, hello, help
)
from command_registry import CommandRegistry, Command

# init registry
def init_registry():
    registry = CommandRegistry()
    all_commands = [
        ('add', '[name] [phone]', add_contact, 'contacts', 'adds new contact or phone to a contact'),
        ('change', '[name] [old_phone] [new_phone]', change_contact, 'contacts', 'changes phone of a contact'),
        ('phone', '[name]', show_phone, 'contacts', 'shows phone of a contact'),
        ('all', '', show_all, 'contacts', 'shows all contacts'),
        ('add-birthday', '[name] [birthday]', add_birthday, 'contacts', 'adds birthday to a contact'),
        ('show-birthday', '[name]', show_birthday, 'contacts', 'shows birthday of a contact'),
        ('birthdays', '', birthdays, 'contacts', 'shows birthdays over upcoming 7 days'),
        ('close', '', close, 'base', 'closes bot'),
        ('exit', '', close, 'base', 'closes bot'),
        ('hello', '', hello, 'base', 'says hello'),
        ('help', '', help, 'help', 'shows all commands')
    ]

    for doc in all_commands:
        name , params, handler, cmd_type, desc = doc
        command = Command(name=name, params=params, handler=handler, cmd_type=cmd_type, description=desc)
        registry.add_command(command)

    return registry