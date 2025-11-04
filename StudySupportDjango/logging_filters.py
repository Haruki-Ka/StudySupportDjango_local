import logging
from typing import Dict, Any


class InjectExtraDefaults(logging.Filter):
    """
    Ensure specific LogRecord attributes exist so formatters that reference them
    don't raise KeyError when a record doesn't provide those extras.

    Example usage in Django settings LOGGING dict:
    filters = {
        'extra_defaults': {
            '()': 'StudySupportDjango.logging_filters.InjectExtraDefaults',
            'defaults': {'error_id': '-', 'post_id': '-', 'user_id': '-'},
        }
    }
    """

    def __init__(self, defaults: Dict[str, Any] | None = None) -> None:
        super().__init__()
        self.defaults = defaults or {}

    def filter(self, record: logging.LogRecord) -> bool:
        for key, value in self.defaults.items():
            if not hasattr(record, key):
                setattr(record, key, value)
        return True
