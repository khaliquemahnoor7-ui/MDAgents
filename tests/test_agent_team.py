"""Tests for the AgentTeam ADT.

Blackbox partitions:
  members    : moderator only (lower boundary) | with specialists | invalid
  difficulty : basic | intermediate | advanced | unrecognised
Whitebox: rep exposure audit, and checkRep catching a corrupted rep.
"""
import pytest

from mdcep.agent_team import MODERATOR, AgentTeam, parse_difficulty
from mdcep.llm import FakeLLMClient
from mdcep.models import MedicalCase

CASE = MedicalCase("c1", "Which drug?", {"A": "Aspirin", "B": "Ibuprofen"})


def team(replies=("basic", "A"), roles=(MODERATOR, "cardiologist", "nurse")):
    return AgentTeam(FakeLLMClient(replies), list(roles))


@pytest.mark.parametrize("reply, expected", [
    ("basic", "basic"),
    ("Intermediate.", "intermediate"),
    ("not basic, advanced", "advanced"),
    ("unsure", "advanced"),
])
def test_parse_difficulty(reply, expected):
    assert parse_difficulty(reply) == expected


def test_parse_difficulty_rejects_non_string():
    with pytest.raises(TypeError):
        parse_difficulty(None)


def test_basic_case_uses_one_specialist():
    record = team().route(CASE)
    assert (record.difficulty, record.members, record.answer) == (
        "basic", ("cardiologist",), "A")


def test_moderator_alone_answers_a_basic_case():
    assert team(roles=[MODERATOR]).route(CASE).members == (MODERATOR,)


@pytest.mark.parametrize("level", ["intermediate", "advanced"])
def test_harder_case_consults_everyone_then_moderator(level):
    llm = FakeLLMClient([level, "heart", "care", "B"])
    record = AgentTeam(llm, [MODERATOR, "cardiologist", "nurse"]).route(CASE)
    assert record.answer == "B"
    assert record.members == (MODERATOR, "cardiologist", "nurse")
    assert "cardiologist: heart" in llm.prompts()[-1]
    assert "nurse: care" in llm.prompts()[-1]


def test_blank_answer_rejected():
    with pytest.raises(ValueError):
        team(replies=["basic", ""]).route(CASE)


def test_route_rejects_non_case():
    with pytest.raises(TypeError):
        team().route("case")


@pytest.mark.parametrize("roles, error", [
    ([], ValueError),
    (["nurse"], ValueError),
    ([MODERATOR, MODERATOR], ValueError),
    ([MODERATOR, " "], ValueError),
    ([MODERATOR, 1], TypeError),
    (MODERATOR, TypeError),
])
def test_invalid_members_rejected(roles, error):
    with pytest.raises(error):
        AgentTeam(FakeLLMClient(["a"]), roles)


def test_invalid_llm_rejected():
    with pytest.raises(TypeError):
        AgentTeam("llm", [MODERATOR])


def test_add_and_remove_member():
    t = team(roles=[MODERATOR])
    t.add_member("nurse")
    assert t.members() == [MODERATOR, "nurse"]
    t.remove_member("nurse")
    assert t.members() == [MODERATOR]


@pytest.mark.parametrize("method, role", [
    ("add_member", "nurse"),
    ("add_member", ""),
    ("remove_member", MODERATOR),
    ("remove_member", "dentist"),
])
def test_bad_change_rejected_and_team_unchanged(method, role):
    t = team()
    before = t.members()
    with pytest.raises(ValueError):
        getattr(t, method)(role)
    assert t.members() == before


# ---- rep exposure audit (whitebox) ----
def test_changing_the_input_list_does_not_change_the_team():
    roles = [MODERATOR, "nurse"]
    t = AgentTeam(FakeLLMClient(["a"]), roles)
    roles.clear()
    assert t.members() == [MODERATOR, "nurse"]


def test_changing_the_returned_list_does_not_change_the_team():
    t = team()
    t.members().clear()
    assert MODERATOR in t.members()


def test_record_is_unaffected_by_later_team_changes():
    t = team(replies=["advanced", "x", "y", "B"])
    record = t.route(CASE)
    t.remove_member("nurse")
    assert "nurse" in record.members


def test_check_rep_catches_a_corrupted_team():
    t = team()
    t._members.remove(MODERATOR)                     # break the invariant
    with pytest.raises(AssertionError):
        t.members()