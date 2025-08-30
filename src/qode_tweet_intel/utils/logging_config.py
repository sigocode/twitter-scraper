import logging
from rich.logging import RichHandler
import numpy

def setup_logging(level: str = "INFO"):
    logging.basicConfig(
        level=getattr(logging, level.upper(), logging.INFO),
        format="%(message)s",
        datefmt="[%X]",
        handlers=[RichHandler(rich_tracebacks=True, markup=True, show_time=True)]
    )
    return logging.getLogger("qode")

print(numpy.__version__)
