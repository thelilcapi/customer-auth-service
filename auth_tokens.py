import time


def is_session_valid(issued_at: int, ttl_seconds: int, now: int | None = None) -> bool:
    current = int(time.time()) if now is None else now
    if ttl_seconds <= 0:
        return False
    return (current - issued_at) < ttl_seconds
