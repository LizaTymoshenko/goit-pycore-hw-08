import readline

from adress_book import AddressBook
from commands import init_registry
from assistant import parse_input
from exceptions import SessionEnd
from command_registry import CommandRegistry
from storage import load_data, save_data

# all commands
def execute_command(command, args, book: AddressBook, registry: CommandRegistry):
    cmd = registry.find_command(command)
    if cmd is not None:
        return cmd.execute(args, book, registry)
    else:
        return "Invalid command. Type 'help' to see all available commands"

# main
def main():
    book = load_data()
    registry = init_registry()
    print("Welcome to the assistant bot!")

    try:
        while True:
            user_input = input("Enter a command: ")
            try:
                command, *args = parse_input(user_input)
            except ValueError:
                print("Please enter a valid command. Type 'help' to see all available commands.")
                continue

            print(execute_command(command, args, book, registry))
                
    except (KeyboardInterrupt, EOFError, SessionEnd):
        print('Goood bye!')

    finally:
        save_data(book)


if __name__ == '__main__':
    main()
