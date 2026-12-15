"""MDL: turn source text into an immutable abstract syntax tree (AST).

Error recovery: the tokens are split after each ';' and every rule is parsed
on its own, so one bad rule is reported and skipped while the rest load.
"""
from dataclasses import dataclass
from typing import Optional, Tuple, Union

from antlr4 import CommonTokenStream, InputStream, Token
from antlr4.error.ErrorListener import ErrorListener
from antlr4.ListTokenSource import ListTokenSource

from mdcep.gen.MDLLexer import MDLLexer
from mdcep.gen.MDLParser import MDLParser
from mdcep.gen.MDLVisitor import MDLVisitor
from mdcep.models import VALID_DIFFICULTIES

DECISIONS = ("single_answer", "majority_vote", "team_reports")
RANGES = {"agents": (1, 10), "teams": (1, 5), "team_size": (1, 5),
          "shots": (0, 10), "rounds": (1, 10), "turns": (1, 10),
          "temperature": (0.0, 1.0)}


# ---- AST nodes (all immutable) ----
@dataclass(frozen=True)
class Num:
    value: float


@dataclass(frozen=True)
class Str:
    value: str


@dataclass(frozen=True)
class Field:
    name: str


Operand = Union[Num, Str, Field]


@dataclass(frozen=True)
class Compare:
    left: Operand
    op: str
    right: Operand


@dataclass(frozen=True)
class IsEmpty:
    operand: Operand


@dataclass(frozen=True)
class InList:
    operand: Operand
    items: Tuple[Operand, ...]
    negated: bool


@dataclass(frozen=True)
class Truthy:
    operand: Operand


@dataclass(frozen=True)
class Not:
    expr: "Expr"


@dataclass(frozen=True)
class And:
    left: "Expr"
    right: "Expr"


@dataclass(frozen=True)
class Or:
    left: "Expr"
    right: "Expr"


Expr = Union[Compare, IsEmpty, InList, Truthy, Not, And, Or]


@dataclass(frozen=True)
class Action:
    kind: str
    target: Optional[str] = None
    arg: Union[str, float, None] = None


@dataclass(frozen=True)
class Rule:
    name: str
    condition: Expr
    actions: Tuple[Action, ...]


@dataclass(frozen=True)
class ParseResult:
    """The rules that loaded and one message for every rule that did not."""
    rules: Tuple[Rule, ...]
    errors: Tuple[str, ...]


# ---- parse tree to AST ----
class _AstBuilder(MDLVisitor):
    """Visit an error-free parse tree and build AST nodes.

    Raises ValueError when a rule is well formed but has an illegal value.
    """

    def visitRuleDecl(self, ctx):
        actions = tuple(self.visit(a) for a in ctx.actionList().action())
        return Rule(ctx.ID().getText(), self.visit(ctx.expr()), actions)

    def visitOperand(self, ctx):
        if ctx.NUMBER():
            return Num(float(ctx.getText()))
        if ctx.STRING():
            return Str(ctx.getText()[1:-1])
        return Field(ctx.getText())

    def visitNotExpr(self, ctx):
        return Not(self.visit(ctx.expr()))

    def visitAndExpr(self, ctx):
        return And(self.visit(ctx.expr(0)), self.visit(ctx.expr(1)))

    def visitOrExpr(self, ctx):
        return Or(self.visit(ctx.expr(0)), self.visit(ctx.expr(1)))

    def visitParenExpr(self, ctx):
        return self.visit(ctx.expr())

    def visitCompareExpr(self, ctx):
        return Compare(self.visit(ctx.operand(0)), ctx.CMP().getText(),
                       self.visit(ctx.operand(1)))

    def visitEmptyExpr(self, ctx):
        return IsEmpty(self.visit(ctx.operand()))

    def visitInExpr(self, ctx):
        items = tuple(self.visit(o) for o in ctx.valueList().operand())
        negated = any(c.getText() == "not" for c in ctx.getChildren())
        return InList(self.visit(ctx.operand()), items, negated)

    def visitBoolExpr(self, ctx):
        return Truthy(self.visit(ctx.operand()))

    def visitSetLevelAction(self, ctx):
        level = ctx.STRING().getText()[1:-1]
        if level not in VALID_DIFFICULTIES:
            raise ValueError(f"unknown level '{level}'")
        return Action("set_level", "level", level)

    def visitSetAction(self, ctx):
        name = ctx.ID().getText()
        text = ctx.NUMBER().getText()
        if name not in RANGES:
            raise ValueError(f"unknown setting '{name}'")
        if name != "temperature" and "." in text:
            raise ValueError(f"{name} must be a whole number")
        low, high = RANGES[name]
        value = float(text) if name == "temperature" else int(text)
        if not low <= value <= high:
            raise ValueError(f"{name} must be between {low} and {high}")
        return Action("set", name, value)

    def visitDecideAction(self, ctx):
        rule = ctx.STRING().getText()[1:-1]
        if rule not in DECISIONS:
            raise ValueError(f"unknown decision rule '{rule}'")
        return Action("decide", "decide", rule)

    def visitStopAction(self, ctx):
        return Action("stop_discussion")

    def visitSaveAction(self, ctx):
        return Action("save_results")

    def visitRejectAction(self, ctx):
        return Action("reject", "error", ctx.STRING().getText()[1:-1])


class _Collector(ErrorListener):
    """Record syntax errors instead of printing them."""

    def __init__(self):
        self.messages = []

    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        self.messages.append(f"line {line}:{column} {msg}")


def _split_rules(source):
    """Return the tokens of source in groups, each ending at a ';'."""
    groups, current = [], []
    for token in MDLLexer(InputStream(source)).getAllTokens():
        current.append(token)
        if token.text == ";":
            groups.append(current)
            current = []
    if current:
        groups.append(current)
    return groups


def parse_program(source: str) -> ParseResult:
    """Parse MDL source, skipping over bad rules.

    Requires: source is a string.
    Ensures: rules holds every valid rule in source order, with unique names;
        errors has one message for each rule that was skipped. Bad MDL never
        raises an exception.
    Raises: TypeError if source is not a string.
    """
    if not isinstance(source, str):
        raise TypeError("source must be a string")
    rules, errors, names = [], [], set()
    for tokens in _split_rules(source):
        parser = MDLParser(CommonTokenStream(ListTokenSource(tokens)))
        collector = _Collector()
        parser.removeErrorListeners()
        parser.addErrorListener(collector)
        tree = parser.ruleDecl()
        line = tokens[0].line
        if collector.messages:
            errors.append(collector.messages[0])     # first error per rule
        elif parser.getTokenStream().LA(1) != Token.EOF:
            errors.append(f"line {line}: unexpected text after ';'")
        else:
            try:
                rule = _AstBuilder().visit(tree)
            except ValueError as problem:
                errors.append(f"line {line}: {problem}")
                continue
            if rule.name in names:
                errors.append(f"line {line}: duplicate rule '{rule.name}'")
                continue
            names.add(rule.name)
            rules.append(rule)
    return ParseResult(tuple(rules), tuple(errors))