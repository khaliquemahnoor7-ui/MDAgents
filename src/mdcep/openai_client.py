"""A real language model behind LLMClient, for any OpenAI-compatible API.

Free options that speak this protocol: Groq, Google Gemini (its OpenAI
compatibility endpoint), OpenRouter free models, and a local Ollama server.
Only the standard library is used.
"""
import json
import os
import threading
import time
import urllib.error
import urllib.request

from mdcep.llm import LLMClient

DEFAULT_BASE_URL = "https://api.groq.com/openai/v1"
DEFAULT_MODEL = "openai/gpt-oss-20b"
RETRY_STATUSES = (429, 500, 502, 503, 504)


class OpenAICompatibleClient(LLMClient):
    """Ask a hosted model through the chat completions endpoint.

    Thread safety argument:
        The fields never change after construction, and each call builds its
        own request. The only shared mutable state is _next_slot, which is
        read and updated under _lock. That also spaces calls by min_interval
        seconds across all threads, to stay inside a free tier's rate limit.

    Requires: base_url, api_key and model are non-blank strings;
        timeout > 0, retries >= 0, backoff >= 0, min_interval >= 0.
    Raises: TypeError or ValueError if an argument is invalid.
    """

    def __init__(self, base_url, api_key, model, timeout=60.0, retries=3,
                 backoff=2.0, min_interval=0.0):
        for name, value in (("base_url", base_url), ("api_key", api_key),
                            ("model", model)):
            if not isinstance(value, str):
                raise TypeError(f"{name} must be a string")
            if not value.strip():
                raise ValueError(f"{name} must not be blank")
        if timeout <= 0 or retries < 0 or backoff < 0 or min_interval < 0:
            raise ValueError("timeout must be positive, others not negative")
        self._url = base_url.rstrip("/") + "/chat/completions"
        self._api_key = api_key
        self._model = model
        self._timeout = timeout
        self._retries = retries
        self._backoff = backoff
        self._min_interval = min_interval
        self._lock = threading.Lock()
        self._next_slot = 0.0                        # guarded by _lock

    @classmethod
    def from_env(cls, **options):
        """Build a client from LLM_API_KEY, LLM_BASE_URL and LLM_MODEL.

        Requires: LLM_API_KEY is set. The other two have defaults (Groq).
        Raises: RuntimeError if LLM_API_KEY is missing.
        """
        key = os.environ.get("LLM_API_KEY", "").strip()
        if not key:
            raise RuntimeError("set LLM_API_KEY to your API key")
        return cls(os.environ.get("LLM_BASE_URL", DEFAULT_BASE_URL), key,
                   os.environ.get("LLM_MODEL", DEFAULT_MODEL), **options)

    def _wait_for_slot(self):
        with self._lock:
            now = time.monotonic()
            slot = max(now, self._next_slot)
            self._next_slot = slot + self._min_interval
        if slot > now:
            time.sleep(slot - now)

    def ask(self, prompt: str) -> str:
        """Send the prompt to the model and return its reply text.

        Requires: prompt is a non-blank string.
        Ensures: the result is a string. Rate-limit and server errors are
            retried with growing pauses.
        Raises:
            TypeError: if prompt is not a string.
            ValueError: if prompt is blank.
            RuntimeError: if the call fails after the retries, or the
                reply has an unexpected shape.
        """
        if not isinstance(prompt, str):
            raise TypeError("prompt must be a string")
        if not prompt.strip():
            raise ValueError("prompt must not be blank")
        body = json.dumps({"model": self._model, "temperature": 0.0,
                           "messages": [{"role": "user",
                                         "content": prompt}]}).encode()
        for attempt in range(self._retries + 1):
            self._wait_for_slot()
            request = urllib.request.Request(self._url, data=body, headers={
                "Content-Type": "application/json",
                "User-Agent": "mdcep-client/1.0",
                "Authorization": f"Bearer {self._api_key}"})
            try:
                with urllib.request.urlopen(request,
                                            timeout=self._timeout) as reply:
                    return self._text(json.load(reply))
            except urllib.error.HTTPError as problem:
                if problem.code not in RETRY_STATUSES:
                    detail = problem.read(300).decode("utf-8", "replace")
                    raise RuntimeError(
                        f"model returned HTTP {problem.code}: {detail}")
            except (urllib.error.URLError, TimeoutError):
                pass                                 # network trouble: retry
            if attempt < self._retries:
                time.sleep(self._backoff * (2 ** attempt))
        raise RuntimeError("model did not answer after retries")

    @staticmethod
    def _text(data) -> str:
        try:
            text = data["choices"][0]["message"]["content"]
        except (KeyError, IndexError, TypeError):
            raise RuntimeError("unexpected reply shape from model")
        if not isinstance(text, str):
            raise RuntimeError("model reply has no text")
        return text
