"""Tests for parse_program: AST construction and error recovery.

Partitions:
  source : empty | valid | one bad rule among good ones | several bad rules
  errors : syntax | unknown character | illegal value | duplicate name
"""
from dataclasses import FrozenInstanceError
from pathlib import Path

import pytest

from mdcep.dsl import (Action, And, Compare, Field, InList, Not, Or, Str,
                       Truthy, parse_program)

RULES = Path(__file__).parent.parent / "policies" / "rules.mdl"
GOOD = "rule ok: when a then save_results;"


def condition(text):
    result = parse_program(f"rule r: when {text} then save_results;")
    assert result.errors == ()
    return result.rules[0].condition


def test_rules_file_loads_without_errors():
    result = parse_program(RULES.read_text(encoding="utf-8"))
    assert result.errors == ()
    assert len(result.rules) == 12


def test_empty_source():
    result = parse_program("")
    assert (result.rules, result.errors) == ((), ())


def test_comparison_node():
    assert condition('level == "basic"') == Compare(
        Field("level"), "==", Str("basic"))


def test_precedence_in_the_tree():
    assert condition("a or not b and c") == Or(
        Truthy(Field("a")),
        And(Not(Truthy(Field("b"))), Truthy(Field("c"))))


def test_not_in_list():
    assert condition('model not in ["x", "y"]') == InList(
        Field("model"), (Str("x"), Str("y")), True)


def test_actions_keep_their_order():
    rule = parse_program(
        'rule r: when a then set agents 5, decide "majority_vote";').rules[0]
    assert rule.actions == (Action("set", "agents", 5),
                            Action("decide", "decide", "majority_vote"))


@pytest.mark.parametrize("bad", [
    "rule bad: when then save_results;",             # syntax
    "rule bad: when a then explode;",                # unknown action
    "rule bad: when a then save_results @;",         # unknown character
    'rule bad: when a then set_level "easy";',       # illegal level
    "rule bad: when a then set agents 99;",          # out of range
    "rule bad: when a then set agents 1.5;",         # not a whole number
    'rule bad: when a then decide "coin_flip";',     # unknown decision
])
def test_bad_rule_is_skipped_and_the_next_one_loads(bad):
    result = parse_program(bad + "\n" + GOOD)
    assert [r.name for r in result.rules] == ["ok"]
    assert len(result.errors) == 1


def test_every_bad_rule_is_reported():
    result = parse_program("nonsense;\n" + GOOD + "\nrule x: when;")
    assert len(result.rules) == 1
    assert len(result.errors) == 2


def test_missing_final_semicolon():
    result = parse_program("rule r: when a then save_results")
    assert result.rules == ()
    assert len(result.errors) == 1


def test_duplicate_name_keeps_the_first_rule():
    result = parse_program(GOOD + GOOD)
    assert len(result.rules) == 1
    assert "duplicate" in result.errors[0]


def test_semicolon_inside_a_string_does_not_split_the_rule():
    result = parse_program('rule r: when a then reject "no; stop";')
    assert result.errors == ()


def test_ast_cannot_be_changed():
    rule = parse_program(GOOD).rules[0]
    with pytest.raises(FrozenInstanceError):
        rule.name = "other"


def test_non_string_source_rejected():
    with pytest.raises(TypeError):
        parse_program(None)