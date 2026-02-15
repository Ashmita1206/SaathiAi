"""Tests for security utilities."""

import pytest
from app.core.security import SessionManager


def test_create_session():
    """Test session ID creation."""
    session_id = SessionManager.create_session()
    assert session_id is not None
    assert len(session_id) == 36  # UUID format
    assert "-" in session_id


def test_validate_session_valid():
    """Test validation of valid session ID."""
    session_id = SessionManager.create_session()
    assert SessionManager.validate_session(session_id) is True


def test_validate_session_invalid():
    """Test validation of invalid session ID."""
    assert SessionManager.validate_session("invalid-id") is False
    assert SessionManager.validate_session("") is False
    assert SessionManager.validate_session("12345") is False


def test_unique_session_ids():
    """Test that generated session IDs are unique."""
    ids = [SessionManager.create_session() for _ in range(100)]
    assert len(ids) == len(set(ids))  # All unique
