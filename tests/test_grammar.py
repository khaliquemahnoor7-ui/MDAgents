"""Blackbox tests for the MDL.g4 grammar.

Partitions:
  condition : comparison | emptiness | membership | not, and, or, brackets
  invalid   : missing ';' | missing name | unknown action
              | unknown character | empty program
"""
from pathlib import Path

import pytest
from antlr4 import CommonTokenStream, InputStream

from mdcep.gen.MDLLexer import MDLLexer
from mdcep.gen.MDLParser import MDLParser

RULES = Path(__file__).parent.parent / "policies" / "rules.mdl"


def parse(text):
    """Return (parser, tree) for an MDL program."""
    parser = MDLParser(CommonTokenStream(MDLLexer(InputStream(text))))
    parser.removeErrorListeners()                    # keep test output clean
    return parser, parser.program()


def errors(text):
    return parse(text)[0].getNumberOfSyntaxErrors()


def rule(condition):
    return f"rule r: when {condition} then save_results;"


def test_rules_file_has_twelve_rules():
    parser, tree = parse(RULES.read_text(encoding="utf-8"))
    assert parser.getNumberOfSyntaxErrors() == 0
    assert len(tree.ruleDecl()) == 12


@pytest.mark.parametrize("condition", [
    'level == "basic"',
    "error is empty",
    'model not in ["gpt-4", "gemini-pro"]',
    "not everyone_silent",
    "(a or b) and c",
])
def test_valid_condition(condition):
    assert errors(rule(condition)) == 0


def test_and_binds_tighter_than_or():
    _, tree = parse(rule("a or b and c"))
    assert isinstance(tree.ruleDecl(0).expr(), MDLParser.OrExprContext)


@pytest.mark.parametrize("program", [
    "rule r: when a then save_results",              # missing ';'
    "rule : when a then save_results;",              # missing name
    "rule r: when a then explode;",                  # unknown action
    rule("a") + " @",                                # unknown character
    "",                                              # empty program
])
def test_invalid_program_reports_errors(program):
    assert errors(program) > 0