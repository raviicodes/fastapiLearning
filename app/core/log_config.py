

import sys

import logging


def setup_logging(level:str):

    logger = logging.getLogger();
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(logging.Formatter("%(asctime)s | %(levelname)s | %(name)s | %(message)s"))
    logger.handlers.clear()
    logger.addHandler(console_handler)
    logger.setLevel(level)

    for name in ( 'uvicorn','uvicorn.error','uvicorn.access'):
        lg = logging.getLogger(name)
        lg.handlers.clear()
        lg.propagate = True
    