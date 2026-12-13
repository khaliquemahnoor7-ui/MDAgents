# Generated from grammar/MDL.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .MDLParser import MDLParser
else:
    from MDLParser import MDLParser

# This class defines a complete generic visitor for a parse tree produced by MDLParser.

class MDLVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by MDLParser#program.
    def visitProgram(self, ctx:MDLParser.ProgramContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MDLParser#ruleDecl.
    def visitRuleDecl(self, ctx:MDLParser.RuleDeclContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MDLParser#AndExpr.
    def visitAndExpr(self, ctx:MDLParser.AndExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MDLParser#BoolExpr.
    def visitBoolExpr(self, ctx:MDLParser.BoolExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MDLParser#CompareExpr.
    def visitCompareExpr(self, ctx:MDLParser.CompareExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MDLParser#EmptyExpr.
    def visitEmptyExpr(self, ctx:MDLParser.EmptyExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MDLParser#NotExpr.
    def visitNotExpr(self, ctx:MDLParser.NotExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MDLParser#InExpr.
    def visitInExpr(self, ctx:MDLParser.InExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MDLParser#ParenExpr.
    def visitParenExpr(self, ctx:MDLParser.ParenExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MDLParser#OrExpr.
    def visitOrExpr(self, ctx:MDLParser.OrExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MDLParser#operand.
    def visitOperand(self, ctx:MDLParser.OperandContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MDLParser#valueList.
    def visitValueList(self, ctx:MDLParser.ValueListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MDLParser#actionList.
    def visitActionList(self, ctx:MDLParser.ActionListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MDLParser#SetLevelAction.
    def visitSetLevelAction(self, ctx:MDLParser.SetLevelActionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MDLParser#SetAction.
    def visitSetAction(self, ctx:MDLParser.SetActionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MDLParser#DecideAction.
    def visitDecideAction(self, ctx:MDLParser.DecideActionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MDLParser#StopAction.
    def visitStopAction(self, ctx:MDLParser.StopActionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MDLParser#SaveAction.
    def visitSaveAction(self, ctx:MDLParser.SaveActionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MDLParser#RejectAction.
    def visitRejectAction(self, ctx:MDLParser.RejectActionContext):
        return self.visitChildren(ctx)



del MDLParser