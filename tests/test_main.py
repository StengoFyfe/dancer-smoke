import json
import tomllib
from pathlib import Path

from app.main import app


def call(path):
    captured = {}

    def start_response(status, headers):
        captured["status"] = status

    body = b"".join(app({"PATH_INFO": path, "REQUEST_METHOD": "GET"}, start_response))
    return captured["status"], json.loads(body)


def test_healthz():
    assert call("/healthz") == ("200 OK", {"status": "ok"})


def test_unknown_path_is_404():
    status, _ = call("/nope")
    assert status == "404 Not Found"


def test_version_body():
    with open(Path(__file__).resolve().parent.parent / "pyproject.toml", "rb") as f:
        expected = tomllib.load(f)["project"]["version"]
    status, body = call("/version")
    assert status == "200 OK"
    assert body == {"name": "dancer-smoke", "version": expected}


def test_version_content_type():
    captured = {}

    def start_response(status, headers):
        captured["status"] = status
        captured["headers"] = dict(headers)

    app({"PATH_INFO": "/version", "REQUEST_METHOD": "GET"}, start_response)
    assert captured["status"] == "200 OK"
    assert captured["headers"]["Content-Type"] == "application/json"
