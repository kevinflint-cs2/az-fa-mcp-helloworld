"""Tests for Azure Functions."""

import json
from unittest.mock import Mock

import azure.functions as func

from function_app import http_trigger, timer_trigger

UTF8_ENCODING = "utf-8"


def test_http_trigger_with_name_param() -> None:
    """Test HTTP trigger with name parameter in query string."""
    req = func.HttpRequest(
        method="GET",
        url="/api/hello",
        body=b"",
        params={"name": "Azure"},
    )

    response = http_trigger(req)

    assert response.status_code == 200
    assert "Hello, Azure!" in response.get_body().decode()


def test_http_trigger_with_name_body() -> None:
    """Test HTTP trigger with name in request body."""
    req = func.HttpRequest(
        method="POST",
        url="/api/hello",
        body=json.dumps({"name": "Functions"}).encode(UTF8_ENCODING),
        headers={"Content-Type": "application/json"},
    )

    response = http_trigger(req)

    assert response.status_code == 200
    assert "Hello, Functions!" in response.get_body().decode(UTF8_ENCODING)


def test_http_trigger_without_name() -> None:
    """Test HTTP trigger without name parameter."""
    req = func.HttpRequest(
        method="GET",
        url="/api/hello",
        body=b"",
    )

    response = http_trigger(req)

    assert response.status_code == 200
    assert "Pass a name" in response.get_body().decode()


def test_timer_trigger() -> None:
    """Test timer trigger function."""
    timer = Mock(spec=func.TimerRequest)
    timer.past_due = False

    # Should not raise any exceptions
    timer_trigger(timer)


def test_timer_trigger_past_due() -> None:
    """Test timer trigger when past due."""
    timer = Mock(spec=func.TimerRequest)
    timer.past_due = True

    # Should not raise any exceptions
    timer_trigger(timer)
