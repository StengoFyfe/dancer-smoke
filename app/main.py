"""dancer-smoke: a tiny stdlib-only WSGI service.

It exists as a throwaway target for the dancer factory's end-to-end smoke run
on heliopause (solveig-code-dancer feature 0024). No third-party dependencies:
the factory's python gate runs `python3 -m pytest` without installing anything.
"""

import json
import tomllib
from pathlib import Path
from wsgiref.simple_server import make_server


def _json(start_response, status, payload):
    body = json.dumps(payload).encode()
    start_response(status, [("Content-Type", "application/json"), ("Content-Length", str(len(body)))])
    return [body]


with open(Path(__file__).resolve().parent.parent / "pyproject.toml", "rb") as f:
    VERSION = tomllib.load(f)["project"]["version"]


def app(environ, start_response):
    path = environ.get("PATH_INFO", "/")
    if path == "/healthz":
        return _json(start_response, "200 OK", {"status": "ok"})
    if path == "/version":
        return _json(start_response, "200 OK", {"name": "dancer-smoke", "version": VERSION})
    return _json(start_response, "404 Not Found", {"error": "not found"})


if __name__ == "__main__":
    with make_server("127.0.0.1", 8000, app) as srv:
        srv.serve_forever()
