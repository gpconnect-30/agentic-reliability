"""Application logging setup."""

import logging

from agentic_reliability.config import Settings


def configure_logging(settings: Settings) -> None:
    """Configure concise process-wide logging for the application."""
    logging.basicConfig(
        level=settings.log_level,
        format="%(asctime)s %(levelname)s %(name)s %(message)s",
    )
