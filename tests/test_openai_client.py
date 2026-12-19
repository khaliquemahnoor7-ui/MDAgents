"""Tests for OpenAICompatibleClient against a local fake server.

No key and no network are needed. Partitions:
  status : 200 | 429 then 200 | 429 forever | 401 | malformed body
  prompt : valid | blank | not a string
  args   : valid | blank text | bad number
"""
import json
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

import pytest

from mdcep.openai_client import OpenAICompatibleClient


@pytest.fixture
def server():
    """Start a fake API. Set server.script to a list of (status, body)."""
    class Handler(BaseHTTPRequestHandler):
        def do_POST(self):
            length = int(self.headers["Content-Length"])
            server.seen.append((self.path, self.headers["Authorization"],
                                json.loads(self.rfile.read(length))))
            status, body = (server.script.pop(0) if len(server.script) > 1
                            else server.script[0])
            data = json.dumps(body).encode()
            self.send_response(status)
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def log_message(self, *args):
            pass

    httpd = HTTPServer(("127.0.0.1", 0), Handler)
    httpd.seen, httpd.script = [], [(200, ok("hi"))]
    server = httpd
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    yield httpd
    httpd.shutdown()
    httpd.server_close()


def ok(text):
    return {"choices": [{"message": {"content": text}}]}


def client(server, **options):
    options.setdefault("backoff", 0.01)
    return OpenAICompatibleClient(
        f"http://127.0.0.1:{server.server_port}/v1/", "secret", "m", **options)


def test_reply_text_is_returned_and_request_is_well_formed(server):
    assert client(server).ask("hello") == "hi"
    path, auth, body = server.seen[0]
    assert path == "/v1/chat/completions"
    assert auth == "Bearer secret"
    assert body["model"] == "m"
    assert body["messages"] == [{"role": "user", "content": "hello"}]


def test_rate_limit_is_retried(server):
    server.script = [(429, {}), (429, {}), (200, ok("later"))]
    assert client(server).ask("q") == "later"
    assert len(server.seen) == 3


def test_gives_up_after_the_retries(server):
    server.script = [(503, {})]
    with pytest.raises(RuntimeError):
        client(server, retries=2).ask("q")
    assert len(server.seen) == 3


def test_client_error_is_not_retried(server):
    server.script = [(401, {})]
    with pytest.raises(RuntimeError, match="401"):
        client(server).ask("q")
    assert len(server.seen) == 1


@pytest.mark.parametrize("body", [{}, {"choices": []},
                                  {"choices": [{"message": {"content": None}}]}])
def test_unexpected_reply_shape(server, body):
    server.script = [(200, body)]
    with pytest.raises(RuntimeError):
        client(server).ask("q")


@pytest.mark.parametrize("prompt, error", [
    ("", ValueError), ("  ", ValueError), (None, TypeError),
])
def test_bad_prompt_rejected_before_any_call(server, prompt, error):
    with pytest.raises(error):
        client(server).ask(prompt)
    assert server.seen == []


@pytest.mark.parametrize("args, error", [
    (("", "k", "m"), ValueError), (("u", " ", "m"), ValueError),
    (("u", "k", ""), ValueError), ((None, "k", "m"), TypeError),
])
def test_bad_arguments_rejected(args, error):
    with pytest.raises(error):
        OpenAICompatibleClient(*args)


def test_calls_from_many_threads_all_succeed(server):
    llm = client(server)
    results = []

    def call():
        results.append(llm.ask("q"))

    threads = [threading.Thread(target=call) for _ in range(12)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    assert results == ["hi"] * 12


def test_calls_are_spaced_by_min_interval(server):
    import time
    llm = client(server, min_interval=0.05)
    started = time.monotonic()
    for _ in range(4):
        llm.ask("q")
    assert time.monotonic() - started >= 0.15


def test_from_env_needs_a_key(monkeypatch):
    monkeypatch.delenv("LLM_API_KEY", raising=False)
    with pytest.raises(RuntimeError):
        OpenAICompatibleClient.from_env()


def test_from_env_uses_the_variables(monkeypatch, server):
    monkeypatch.setenv("LLM_API_KEY", "k")
    monkeypatch.setenv("LLM_BASE_URL", f"http://127.0.0.1:{server.server_port}")
    monkeypatch.setenv("LLM_MODEL", "other")
    assert OpenAICompatibleClient.from_env().ask("q") == "hi"
    assert server.seen[0][2]["model"] == "other"