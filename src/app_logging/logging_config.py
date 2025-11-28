# logging_config.py
from asyncio.log import logger
import logging
import os
from opencensus.ext.azure.log_exporter import AzureLogHandler

from .log_filter import CustomDimensionFilter

class CustomFormatter(logging.Formatter):
    def format(self, record):
        base = super().format(record)
        # Add correlation_id if present
        if hasattr(record, "custom_dimensions"):
            base += f" | correlation_id={record.custom_dimensions.get('correlation_id')}"
        return base

def setup_logging():
    logger = logging.getLogger()  # root logger
    connection_string = os.getenv('APPLICATIONINSIGHTS_CONNECTION_STRING')

    if connection_string:
        try:
            handler = AzureLogHandler(connection_string=connection_string)
            handler.addFilter(CustomDimensionFilter())
            logger.addHandler(handler)
        except Exception as e:
            # Fallback to file handler if AzureLogHandler fails
            file_handler = logging.FileHandler("app.log")
            file_handler.addFilter(CustomDimensionFilter())
            formatter = CustomFormatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
            file_handler.setFormatter(formatter)
            logger.addHandler(file_handler)
            logger.error(f"Failed to initialize AzureLogHandler: {e}")

    else:
        file_handler = logging.FileHandler("app.log")
        file_handler.addFilter(CustomDimensionFilter())
        formatter = CustomFormatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    # Ensure all StreamHandlers use UTF-8 encoding
    for handler in logger.handlers:
        if isinstance(handler, logging.StreamHandler):
            handler.stream.reconfigure(encoding='utf-8')        

    logger.setLevel(logging.INFO)