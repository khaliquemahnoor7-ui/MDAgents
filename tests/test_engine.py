"""Tests for the execution engine.

Partitions:
  level source : fixed | adaptive | unrecognised label
  extras       : silent debate | other dataset | unsupported model
  invalid      : missing setting | unknown name | unorderable comparison
"""
from dataclasses import FrozenInstanceError
from pathlib import Path

import pytest

from mdcep.dsl import parse_program
from mdcep.engine import Plan, evaluate

RULES = parse_program(
    (Path(__file__).parent.parent / "policies" / "rules.mdl")
    .read_text(encoding="utf-8")).rules


def setting(**changes):
    base = dict(difficulty="adaptive", llm_label="basic", dataset="medqa",
                model="gpt-4o-mini", everyone_silent=False)
    return {**base, **changes}


@pytest.mark.parametrize("level, agents, teams, decide", [
    ("basic", 1, 0, "single_answer"),
    ("intermediate", 5, 0, "majority_vote"),
    ("advanced", 0, 3, "team_reports"),
])
@pytest.mark.parametrize("adaptive", [True, False])
def test_each_level(level, agents, teams, decide, adaptive):
    chosen = (setting(llm_label=level) if adaptive
              else setting(difficulty=level, llm_label=""))
    plan, _ = evaluate(RULES, chosen)
    assert (plan.level, plan.agents, plan.teams, plan.decide) == (
        level, agents, teams, decide)
    assert plan.error == ""


def test_fired_rules_are_listed_in_order():
    _, fired = evaluate(RULES, setting())
    assert fired == ("adaptive_basic", "basic_setup", "save_medqa_results")


def test_debate_stops_when_everyone_is_silent():
    plan, _ = evaluate(RULES, setting(llm_label="intermediate",
                                      everyone_silent=True))
    assert plan.stop_discussion


def test_other_dataset_is_not_saved():
    assert not evaluate(RULES, setting(dataset="other"))[0].save_results


def test_unsupported_model_is_rejected():
    plan, _ = evaluate(RULES, setting(model="llama"))
    assert plan.error == "Unsupported model"


def test_unrecognised_label_is_an_error_not_silent():
    plan, _ = evaluate(RULES, setting(llm_label="advance"))
    assert (plan.level, plan.error) == ("", "no level selected")


def test_no_rules_gives_an_error():
    assert evaluate((), setting())[0].error == "no level selected"


def test_missing_setting_rejected():
    with pytest.raises(ValueError):
        evaluate(RULES, {"difficulty": "basic"})


@pytest.mark.parametrize("condition", ['colour == "red"', "model > 3"])
def test_bad_condition_rejected(condition):
    rules = parse_program(f"rule r: when {condition} then save_results;").rules
    with pytest.raises(ValueError):
        evaluate(rules, setting())


def test_setting_is_not_modified():
    given = setting()
    evaluate(RULES, given)
    assert given == setting()


def test_plan_cannot_be_changed():
    with pytest.raises(FrozenInstanceError):
        Plan().level = "basic"