import torch
import logging
from itertools import zip_longest
from rich.logging import RichHandler


logging.basicConfig(level="INFO", format="%(message)s", datefmt="[%X]", handlers=[RichHandler()])
logger = logging.getLogger("logs")

use_cuda = torch.cuda.is_available()
use_mps = torch.backends.mps.is_available()

logger.info(use_cuda)
logger.info(use_mps)



countries = ["Ecuador", "Peru", "Colombia", "USA", "Chile"]
capitals = ["Quito", "Lima", "Bogota", "washington DC", "Santiago"]
cities = ["Guayaquil", "Trujillo", "Medellin", "New York", "Valparaiso"]
countries_and_capitals = zip(countries, capitals, cities)
logger.info(list(countries_and_capitals))
logger.info("You can create a list off iterators")

products = {"apple":0.5, "pineapple": 0.7}
tech_products = {"iPhone": 1000, "Windows": 600}
products_and_tech_products = zip(products.values(), tech_products)
logger.info(list(products_and_tech_products))


def sum_numbers(number_1, number_2, base=10):
    digits_zipped = zip_longest(reversed(str(number_1)), reversed(str(number_2)), fillvalue = 0)
    carry = 0
    result = ""
    for digit_1, digit_2 in digits_zipped:
        sum_of_two = int(digit_1) + int(digit_2) + carry
        if sum_of_two >= base:
            carry = 1
            result = str(sum_of_two % base) + result
        else:
            carry = 0
            result = str(sum_of_two) + result
        
    return int(result)

result = sum_numbers(1896, 345, 10)
logger.info('result is %s', result)
#assert(result, sum(1896, 345))

# zip is useful for parallel iteration
# It takes iterables (lists, dictionaries, tuples, strings, etc. ) and "zips" them into tuples.
# Returns a zip object which is an iterator of tuples

jam = ""
jam = str(1) + jam
jam = str(4) + jam

logger.info(int(jam))