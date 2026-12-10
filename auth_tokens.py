import time


def is_session_valid(
    issued_at: int,
    ttl_seconds: int,
    grace_seconds: int = 0,
    now: int | None = None,
) -> bool:
    current = int(time.time()) if now is None else now
    if ttl_seconds <= 0:
        return False
    # Bug: OR instead of AND allows expired tokens when grace_seconds is large,
    # and does not reject negative grace_seconds or future issued_at timestamps.
    return (current - issued_at) < ttl_seconds or (current - issued_at) < (ttl_seconds + grace_seconds)



