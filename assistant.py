from adress_book import AddressBook, Record
from exceptions import CommandFormatError, SessionEnd
from command_registry import CommandRegistry

# base 
def close():
    raise SessionEnd

def hello():
    return 'How are you?'

def help(registry: CommandRegistry):
    return registry.show_all_commands()

def parse_input(user_input):
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args

# contacts
def add_contact(args, book: AddressBook):
    if len(args) < 2:
        raise CommandFormatError
    name, phone, *_ = args
    record = book.find(name)
    if record:
        return record.add_phone(phone)   
    else:
        record = Record(name)
        if record:
            try:
                record.add_phone(phone)
                return book.add_record(record)
            except ValueError as e:
                return e
        else:
            return 'Could not add contact.'


def change_contact(args, book: AddressBook):
    if len(args) < 3:
        raise CommandFormatError
    name, old_phone, new_phone, *_ = args
    record = book[name]
    return record.edit_phone(old_phone, new_phone)


def show_phone(args, cmd_format: str, book: AddressBook):
    if not args:
        raise CommandFormatError
    elif len(args) > 1:
        raise ValueError("Can return only 1 contact per comand.")
    name = args[0]
    record = book[name]
    return record.show_phones()


def show_all(args, book: AddressBook):
    if not book:
        return "Contact book is empty."
    else:
        return book


def add_birthday(args, book: AddressBook):
    if len(args) < 2:
        raise CommandFormatError
    name, birthday, *_ = args
    record = book[name]
    return record.add_birthday(birthday)


def show_birthday(args, book: AddressBook):
    if len(args) > 1:
        raise CommandFormatError
    name = args[0]
    record = book[name]
    bd = record.show_birthday()
    if not bd:
        return 'Birthday was not added for this contact.' 
    else:
        return bd


def birthdays(args, book: AddressBook):
    if not book:
        return "Contact book is empty."
    elif book.get_all_birthdays():
        congrats = book.get_upcoming_birthdays()
        if not congrats:
            return "No birthdays in upcoming 7 days."
        else:
            return congrats
    else:
        return "No birthdays in the Adress Book."
