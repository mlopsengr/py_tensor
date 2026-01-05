import logging
from rich.logging import RichHandler



logging.basicConfig(level="INFO", format = "%(message)s", datefmt = "[%X]", handlers=[RichHandler()])
logs = logging.getLogger("logs")


logs.info("You can make a list off an iterator object, which returns a list of tuples")

fruits = ["apple", "mango", "pineapple", "orange", "peach"]

enumerated_fruits = enumerate(fruits)
logs.info(list(enumerated_fruits))


for index, element in enumerate(fruits, start=1):
    filename = f"file{index}.png"
    logs.info("%s is file %s", filename, index)