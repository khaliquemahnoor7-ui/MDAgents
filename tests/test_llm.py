"""Blackbox tests for LLMClient and FakeLLMClient.

Partitions:
  replies : one (lower boundary) | several | empty | wrong type
  calls   : within the script | past the end
  prompt  : valid | blank | not a string
"""
import pytest

from mdcep.llm import FakeLLMClient, LLMClient


def test_interface_cannot_be_instantiated():
    with pytest.raises(TypeError):
        LLMClient()


def test_replies_come_in_order():
    llm = FakeLLMClient(["basic", "advanced"])
    assert [llm.ask("q1"), llm.ask("q2")] == ["basic", "advanced"]


@pytest.mark.parametrize("replies", [["only"], ["first", "only"]])
def test_last_reply_repeats(replies):
    llm = FakeLLMClient(replies)
    for _ in replies:
        llm.ask("q")
    assert llm.ask("q") == "only"


def test_empty_script_rejected():
    with pytest.raises(ValueError):
        FakeLLMClient([])


@pytest.mark.parametrize("bad", ["basic", None, ["ok", 1]])
def test_wrong_reply_types_rejected(bad):
    with pytest.raises(TypeError):
        FakeLLMClient(bad)


@pytest.mark.parametrize("prompt, error", [
    ("", ValueError), ("   ", ValueError), (None, TypeError),
])
def test_bad_prompt_rejected_and_not_recorded(prompt, error):
    llm = FakeLLMClient(["a"])
    with pytest.raises(error):
        llm.ask(prompt)
    assert llm.prompts() == ()


def test_prompts_are_recorded_in_order():
    llm = FakeLLMClient(["a"])
    llm.ask("one")
    llm.ask("two")
    assert llm.prompts() == ("one", "two")


def test_changing_the_callers_list_has_no_effect():
    replies = ["a"]
    llm = FakeLLMClient(replies)
    replies[0] = "changed"
    assert llm.ask("q") == "a"