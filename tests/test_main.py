import json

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
