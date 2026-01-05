# The `sort` method only works for lists. (It is a method of the class `list`)
# The `sorted` `function` works for any iterable
# Good programming practice, functions should never modify thier arguments
# You can specify the parameter `reverse` in both of them
# You can also specify a key.

import logging
from rich.logging import RichHandler

logging.basicConfig(level="INFO", format='%(message)s', datefmt="[%X]", handlers=[RichHandler()])
logs = logging.getLogger(__name__)

fruits = ["apple", "watermelon", "pineapple", "grapes"]


logs.info(sorted(fruits))
logs.info("Sorted function sorts like sort method but does not modify the list unlike the sort method %s", fruits)
logs.info(sorted(fruits, reverse=True))

fruits.sort()
logs.info("Notice how the sort method, sorts the list in alphabetical order: %s", fruits)




fruits = {"apple": 40, "watermelon": 50, "pineapple":10, "grapes":15}
logs.info(sorted(fruits))
logs.info(sorted(fruits.values()))
logs.info("Sorts the fruits according to their quantity %s", sorted(fruits, key=lambda fruit: fruits[fruit]))