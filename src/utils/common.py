import os
import dill
import numpy as np

from src.logger import logging
from src.exception import CustomException


def save_object(file_path, obj):
    try:
        dir_path = os.path.dirname(file_path)

        os.makedirs(
            dir_path,
            exist_ok=True
        )

        with open(file_path, "wb") as file_obj:
            dill.dump(obj, file_obj)

        logging.info(
            f"Object saved successfully at {file_path}"
        )

    except Exception as e:
        raise CustomException(e)


def save_numpy_array_data(file_path, array):
    try:
        dir_path = os.path.dirname(file_path)

        os.makedirs(
            dir_path,
            exist_ok=True
        )

        np.save(
            file_path,
            array
        )

        logging.info(
            f"Numpy array saved successfully at {file_path}"
        )

    except Exception as e:
        raise CustomException(e)