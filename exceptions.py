# custom exception for incorect format of the command
class CommandFormatError(ValueError):
    "Returned when number of arguments do not correspond format of the command."
    pass


# session end
class SessionEnd(KeyboardInterrupt):
    "Custom exception for controlled closing of the bot"
    pass