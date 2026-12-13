"""MDL execution engine: apply parsed rules to one run setting."""
import operator
from dataclasses import dataclass, fields, replace

from mdcep.dsl import (And, Compare, Field, InList, IsEmpty, Not, Num, Or,
                       Str, Truthy)

SETTINGS = ("difficulty", "llm_label", "dataset", "model", "everyone_silent")
OPERATORS = {"==": operator.eq, "!=": operator.ne, ">": operator.gt,
             "<": operator.lt, ">=": operator.ge, "<=": operator.le}


@dataclass(frozen=True)
class Plan:
    """How one question is to be run."""
    level: str = ""
    agents: int = 0
    teams: int = 0
    team_size: int = 0
    shots: int = 0
    rounds: int = 0
    turns: int = 0
    temperature: float = 0.0
    decide: str = ""
    stop_discussion: bool = False
    save_results: bool = False
    error: str = ""


def _value(node, env):
    if isinstance(node, (Num, Str)):
        return node.value
    assert isinstance(node, Field), f"not an operand: {node!r}"
    if node.name not in env:
        raise ValueError(f"unknown name '{node.name}'")
    return env[node.name]


def _holds(node, env) -> bool:
    """Return whether a condition is true. Recursion follows the AST."""
    if isinstance(node, Or):
        return _holds(node.left, env) or _holds(node.right, env)
    if isinstance(node, And):
        return _holds(node.left, env) and _holds(node.right, env)
    if isinstance(node, Not):
        return not _holds(node.expr, env)
    if isinstance(node, Truthy):
        return bool(_value(node.operand, env))
    if isinstance(node, IsEmpty):
        return str(_value(node.operand, env)).strip() == ""
    if isinstance(node, InList):
        items = [_value(item, env) for item in node.items]
        return (_value(node.operand, env) in items) != node.negated
    assert isinstance(node, Compare), f"not a condition: {node!r}"
    left, right = _value(node.left, env), _value(node.right, env)
    try:
        return OPERATORS[node.op](left, right)
    except TypeError:
        raise ValueError(f"cannot compare {left!r} {node.op} {right!r}")


def _apply(plan: Plan, action) -> Plan:
    if action.kind in ("stop_discussion", "save_results"):
        return replace(plan, **{action.kind: True})
    return replace(plan, **{action.target: action.arg})


def evaluate(rules, setting):
    """Run the rules in order and return (plan, names of rules that fired).

    Requires: rules is a sequence of Rule, as given by parse_program; setting
        maps exactly the names in SETTINGS to their values.
    Ensures: setting is not modified. Later rules see what earlier rules set.
        If no rule chose a level, plan.error is not empty.
    Raises: ValueError if setting has the wrong names, or a rule reads an
        unknown name or compares values that cannot be ordered.
    """
    if set(setting) != set(SETTINGS):
        raise ValueError(f"setting must have exactly: {', '.join(SETTINGS)}")
    plan, fired = Plan(), []
    for rule in rules:
        env = dict(setting)
        env.update({f.name: getattr(plan, f.name) for f in fields(plan)})
        if _holds(rule.condition, env):
            fired.append(rule.name)
            for action in rule.actions:
                plan = _apply(plan, action)
    if not plan.level and not plan.error:
        plan = replace(plan, error="no level selected")
    assert plan.level or plan.error, "plan has neither a level nor an error"
    return plan, tuple(fired)