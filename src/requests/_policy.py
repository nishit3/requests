"""Default retry policy: idempotent methods retry on connection errors and 502/503/504, with backoff."""

from urllib3.util.retry import Retry

IDEMPOTENT_METHODS = frozenset(["DELETE", "GET", "HEAD", "OPTIONS", "PUT", "TRACE"])
RETRY_STATUSES = frozenset([502, 503, 504])


def default_retry(total=3, backoff_factor=0.5):
    return Retry(total=total, connect=total, read=total, status=total, backoff_factor=backoff_factor,
                 allowed_methods=IDEMPOTENT_METHODS, status_forcelist=RETRY_STATUSES, raise_on_status=False)


DEFAULT_RETRY_POLICY = default_retry()
