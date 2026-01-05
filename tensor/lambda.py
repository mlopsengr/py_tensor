import logging
from rich.logging import RichHandler

logging.basicConfig(level="INFO", format = "%(message)s", datefmt="[%X]", handlers=[RichHandler()])
logs = logging.getLogger("logs")

## LAMBDA FUNCTIONS
# Also called anonymous functions becuase they are unnamed.
# Its syntax is: lambda arguments: expression
# They can take any number of parameters

multiplication = lambda a,b,c : a*b*c
logs.info(multiplication(4,5,2))



lambda_function = [lambda x: x+j for j in range(3)]

first_lambda_function = lambda_function[0]
logs.info("The first lambda function value was %s instead of the expected 5", first_lambda_function(5))
logs.info("This is because the last value is taken (2), because lambda functions are created at runtime")
