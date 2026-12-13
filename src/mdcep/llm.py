"""The language model behind a small interface, so tests need no API calls."""
import threading
from abc import ABC, abstractmethod


class LLMClient(ABC):
    """Something that answers a text prompt with a text reply."""

    @abstractmethod
    def ask(self, prompt: str) -> str:
        """Return the model's reply to the prompt.

        Requires: prompt is a non-blank string.
        Ensures: the result is a string (it may be empty).
        Raises:
            TypeError: if prompt is not a string.
            ValueError: if prompt is blank.
        """


class FakeLLMClient(LLMClient):
    """A scripted LLMClient for tests and offline demos.

    Requires: replies is a non-empty list or tuple of strings.
    Ensures:
        Replies are returned in order; the last one repeats afterwards.
        The replies are copied, so later changes to the caller's list
        have no effect. Safe to share between threads.
    Raises:
        TypeError: if replies or one of its items has the wrong type.
        ValueError: if replies is empty.
    """

    def __init__(self, replies):
        if not isinstance(replies, (list, tuple)):
            raise TypeError("replies must be a list or tuple of strings")
        copied = tuple(replies)                      # defensive copy in
        if not copied:
            raise ValueError("replies must not be empty")
        if not all(isinstance(reply, str) for reply in copied):
            raise TypeError("every reply must be a string")
        self._replies = copied
        self._prompts = []                           # guarded by _lock
        self._lock = threading.Lock()

    def ask(self, prompt: str) -> str:
        """Return the next scripted reply and record the prompt.

        Requires, Raises: as in LLMClient.ask.
        Ensures: the prompt is added to the end of prompts().
        """
        if not isinstance(prompt, str):
            raise TypeError("prompt must be a string")
        if not prompt.strip():
            raise ValueError("prompt must not be blank")
        with self._lock:
            self._prompts.append(prompt)
            index = min(len(self._prompts), len(self._replies)) - 1
            return self._replies[index]

    def prompts(self) -> tuple:
        """Return the prompts received so far, oldest first.

        Ensures: the result is an immutable snapshot.
        """
        with self._lock:
            return tuple(self._prompts)              # defensive copy out