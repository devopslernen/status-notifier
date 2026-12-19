import runpy
import sys

import dotenv
import notifier


class FakeResponse:
    def raise_for_status(self):
        pass


def test_post_incident_sends_title_and_token(monkeypatch):
    calls = []
    monkeypatch.setattr(notifier, "API_TOKEN", "test-token")
    monkeypatch.setattr(notifier.requests, "post", lambda url, **kw: calls.append((url, kw)) or FakeResponse())
    notifier.post_incident("Database slow")
    url, kw = calls[0]
    assert url == notifier.STATUS_URL
    assert kw["json"] == {"title": "Database slow"}
    assert kw["headers"]["Authorization"] == "Bearer test-token"


def test_missing_token_stops(monkeypatch):
    monkeypatch.setattr(notifier, "API_TOKEN", None)
    try:
        notifier.post_incident("x")
    except SystemExit as e:
        assert "API_TOKEN is not set" in str(e)
    else:
        raise AssertionError("expected SystemExit")


def test_dry_run_prints_incident_without_token_or_request(monkeypatch, capsys):
    monkeypatch.delenv("API_TOKEN", raising=False)
    monkeypatch.setattr(dotenv, "load_dotenv", lambda: None)
    monkeypatch.setattr(sys, "argv", ["notifier.py", " Database slow ", "--dry-run"])

    def unexpected_post(*args, **kwargs):
        raise AssertionError("dry run must not call the API")

    monkeypatch.setattr(notifier.requests, "post", unexpected_post)
    runpy.run_module("notifier", run_name="__main__")

    output = capsys.readouterr().out
    assert "Database slow" in output
    assert notifier.STATUS_URL in output
