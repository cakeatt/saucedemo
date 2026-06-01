import logging
import os
from datetime import datetime

def get_logger(name="web_test"):
    logger=logging.getLogger(name)
    logger.setLevel(logging.DEBUG)

    if logger.handlers:
        return logger

    fmt=logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s",
                          datefmt="%Y-%m-%d %H:%M:%S")

    ch=logging.StreamHandler()
    ch.setLevel(logging.INFO)
    ch.setFormatter(fmt)
    logger.addHandler(ch)

    log_dir="logs"
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)
    log_file=os.path.join(log_dir,f"test_{datetime.now():%Y%m%d}.log")
    fh=logging.FileHandler(log_file,encoding="utf-8",mode="w")
    fh.setLevel(logging.DEBUG)
    fh.setFormatter(fmt)
    logger.addHandler(fh)

    return logger