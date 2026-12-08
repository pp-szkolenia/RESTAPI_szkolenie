import logging
import os
import sys

from core.config import config


def configure_logging() -> None:
    log_config: dict = config["logging"]
    log_file: str = f"{log_config['directory']}/{log_config['file']}"
    handlers: list[logging.Handler] = [logging.StreamHandler(sys.stdout)]
    file_error: OSError | None = None

    try:
        os.makedirs(log_config["directory"], exist_ok=True)
        handlers.append(logging.FileHandler(log_file, encoding="utf-8"))
    except OSError as error:
        file_error = error

    logging.basicConfig(
        level=log_config["level"],
        format=log_config["format"],
        datefmt=log_config["timestamp_format"],
        handlers=handlers,
    )
    logging.getLogger("uvicorn.access").disabled = True
    if file_error is not None:
        logging.warning(
            "Log file %s is not writable, logging to stdout only: %s", log_file, file_error
        )