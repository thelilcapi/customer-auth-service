from auth_tokens import is_session_valid


def test_active_session():
    assert is_session_valid(issued_at=1000, ttl_seconds=600, now=1200) is True
