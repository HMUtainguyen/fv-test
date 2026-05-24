class AggregationError(Exception):
    """Base exception for aggregation errors."""
    pass


class InvalidRowError(AggregationError):
    """Raised when CSV row is malformed."""
    pass