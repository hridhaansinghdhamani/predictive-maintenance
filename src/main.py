from src.logger import logging
from src.exception import CustomException
import sys


if __name__ == "__main__":

    try:

        logging.info("Entering try block")

        a = 10 / 0

    except Exception as e:

        logging.error(CustomException(e, sys))
        
        