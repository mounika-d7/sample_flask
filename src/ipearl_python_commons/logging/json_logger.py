from datetime import UTC, datetime
from json import JSONDecodeError, dumps, loads
from logging import Formatter, LogRecord, StreamHandler, getLogger
from typing import Any

from ipearl_python_commons.common_context import request_id, user_claims


class _JsonLogFormatter(Formatter):
    def format(self, record: LogRecord) -> str:
        """
        Formats a LogRecord instance into a JSON string.

        Attempts to parse the log message as JSON; if parsing fails, uses the raw message.
        Constructs a dictionary containing logger metadata, timestamp, log level, message,
        and stack trace (if present), then serializes it to a JSON string.

        Args:
            record (LogRecord): The log record to format.

        Returns:
            str: A JSON-formatted string representing the log record.
        """
        try:
            message = loads(record.getMessage())
        except JSONDecodeError:
            message = record.getMessage()
        log_record = {
            "logger": record.name,
            "location": f"{record.pathname}:{record.lineno}",
            "timestamp": datetime.fromtimestamp(record.created, UTC).isoformat() + "Z",
            "level": record.levelname,
            "message": message,
            "stack_trace": self.formatException(record.exc_info) if record.exc_info else None,
        }
        return dumps(log_record)


class JsonLogger:
    def __init__(self, name: str):
        logger = getLogger(name)
        if not logger.hasHandlers():
            logger.addHandler(StreamHandler())
        for handler in logger.handlers:
            handler.setFormatter(_JsonLogFormatter())
        self.logger = logger

    def _get_final_identifiers(self, log_identifiers: dict[str, Any] | None = None) -> dict[str, Any]:
        """
        Constructs a dictionary of identifiers for logging purposes.

        This method gathers user and request identifiers from context variables,
        and optionally merges additional identifiers provided via the `log_identifiers` argument.

        Args:
            log_identifiers (dict[str, Any] | None): Optional dictionary of additional identifiers to include.

        Returns:
            dict[str, Any]: A dictionary containing the final set of identifiers, including 'user_id' (if available),
                            'request_id', and any additional identifiers provided.
        """
        final_identifiers = {}
        claims = user_claims.get()
        if claims:
            final_identifiers["user_id"] = claims.sub
        final_identifiers["request_id"] = request_id.get() or ""
        if log_identifiers:
            final_identifiers.update(log_identifiers)
        return final_identifiers

    def info(
        self,
        message: str,
        additional_fields: dict[str, Any] | None = None,
        log_identifiers: dict[str, Any] | None = None,
    ):
        """
        Logs an informational message in JSON format.

        Args:
            message (str): The main log message to record.
            additional_fields (dict[str, Any] | None, optional): Extra fields to include in the log entry. Defaults to None.
            log_identifiers (dict[str, Any] | None, optional): Identifiers to associate with the log entry. Defaults to None.

        Returns:
            None
        """
        self.logger.info(
            msg=dumps(
                {
                    "message": message,
                    "additional_fields": additional_fields,
                    "log_identifiers": self._get_final_identifiers(log_identifiers),
                }
            )
        )

    def exception(
        self,
        message: str,
        additional_fields: dict[str, Any] | None = None,
        log_identifiers: dict[str, Any] | None = None,
    ):
        """
        Logs an exception message in JSON format, including optional additional fields and log identifiers.

        Args:
            message (str): The exception message to log.
            additional_fields (dict[str, Any] | None, optional): Additional fields to include in the log entry. Defaults to None.
            log_identifiers (dict[str, Any] | None, optional): Identifiers to associate with the log entry. Defaults to None.

        Returns:
            None
        """
        self.logger.exception(
            msg=dumps(
                {
                    "message": message,
                    "additional_fields": additional_fields,
                    "log_identifiers": self._get_final_identifiers(log_identifiers),
                }
            ),
            exc_info=True,
        )

    def debug(
        self,
        message: str,
        additional_fields: dict[str, Any] | None = None,
        log_identifiers: dict[str, Any] | None = None,
    ):
        """
        Logs a debug-level message in JSON format.

        Args:
            message (str): The main log message to record.
            additional_fields (dict[str, Any] | None, optional): Extra fields to include in the log entry. Defaults to None.
            log_identifiers (dict[str, Any] | None, optional): Identifiers to associate with the log entry, merged with default identifiers. Defaults to None.

        Returns:
            None
        """
        self.logger.debug(
            msg=dumps(
                {
                    "message": message,
                    "additional_fields": additional_fields,
                    "log_identifiers": self._get_final_identifiers(log_identifiers),
                }
            )
        )

    def warning(
        self,
        message: str,
        additional_fields: dict[str, Any] | None = None,
        log_identifiers: dict[str, Any] | None = None,
    ):
        """
        Logs a warning message in JSON format.

        Args:
            message (str): The warning message to log.
            additional_fields (dict[str, Any] | None, optional): Additional fields to include in the log entry. Defaults to None.
            log_identifiers (dict[str, Any] | None, optional): Identifiers to include in the log entry for tracking purposes. Defaults to None.

        Returns:
            None
        """
        self.logger.warning(
            msg=dumps(
                {
                    "message": message,
                    "additional_fields": additional_fields,
                    "log_identifiers": self._get_final_identifiers(log_identifiers),
                }
            )
        )
