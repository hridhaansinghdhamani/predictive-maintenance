import sys

from src.logger import logging
from src.exception import CustomException


if __name__ == "__main__":

    try:
        logging.info("Divide operation started")

        a = 10
        b = 0

        print(a / b)

    except Exception as e:
        logging.error("Exception occurred")

        raise CustomException(e, sys)