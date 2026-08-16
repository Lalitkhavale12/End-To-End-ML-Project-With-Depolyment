# In this file, we are handling the logging of our project.

import logging  # noqa: I001, RUF100
import os
from datetime import datetime

LOG_FILE = f"{datetime.now().strftime('%m_%d_%Y_%H_%M_%S')}.log"  # noqa: DTZ005

logs_path = os.path.join(os.getcwd(), "logs")

os.makedirs(logs_path, exist_ok=True)

LOG_FILE_PATH = os.path.join(logs_path, LOG_FILE)

logging.basicConfig(
    filename=LOG_FILE_PATH,
    format="[%(asctime)s] %(levelname)s - %(filename)s:%(lineno)d - %(funcName)s() - %(message)s",
    level=logging.INFO,
)
