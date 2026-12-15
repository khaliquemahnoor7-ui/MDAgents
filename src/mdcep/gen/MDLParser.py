# Generated from grammar/MDL.g4 by ANTLR 4.13.2
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO

def serializedATN():
    return [
        4,1,29,101,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,1,0,4,0,16,8,0,11,0,12,0,17,1,0,1,0,1,1,1,1,1,1,1,1,1,1,1,1,1,
        1,1,1,1,1,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,3,
        2,44,8,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,3,2,54,8,2,1,2,1,2,1,2,
        1,2,1,2,1,2,5,2,62,8,2,10,2,12,2,65,9,2,1,3,1,3,1,4,1,4,1,4,1,4,
        5,4,73,8,4,10,4,12,4,76,9,4,1,4,1,4,1,5,1,5,1,5,5,5,83,8,5,10,5,
        12,5,86,9,5,1,6,1,6,1,6,1,6,1,6,1,6,1,6,1,6,1,6,1,6,1,6,3,6,99,8,
        6,1,6,0,1,4,7,0,2,4,6,8,10,12,0,1,1,0,24,26,109,0,15,1,0,0,0,2,21,
        1,0,0,0,4,53,1,0,0,0,6,66,1,0,0,0,8,68,1,0,0,0,10,79,1,0,0,0,12,
        98,1,0,0,0,14,16,3,2,1,0,15,14,1,0,0,0,16,17,1,0,0,0,17,15,1,0,0,
        0,17,18,1,0,0,0,18,19,1,0,0,0,19,20,5,0,0,1,20,1,1,0,0,0,21,22,5,
        1,0,0,22,23,5,26,0,0,23,24,5,2,0,0,24,25,5,3,0,0,25,26,3,4,2,0,26,
        27,5,4,0,0,27,28,3,10,5,0,28,29,5,5,0,0,29,3,1,0,0,0,30,31,6,2,-1,
        0,31,32,5,6,0,0,32,54,3,4,2,8,33,34,3,6,3,0,34,35,5,23,0,0,35,36,
        3,6,3,0,36,54,1,0,0,0,37,38,3,6,3,0,38,39,5,9,0,0,39,40,5,10,0,0,
        40,54,1,0,0,0,41,43,3,6,3,0,42,44,5,6,0,0,43,42,1,0,0,0,43,44,1,
        0,0,0,44,45,1,0,0,0,45,46,5,11,0,0,46,47,3,8,4,0,47,54,1,0,0,0,48,
        49,5,12,0,0,49,50,3,4,2,0,50,51,5,13,0,0,51,54,1,0,0,0,52,54,3,6,
        3,0,53,30,1,0,0,0,53,33,1,0,0,0,53,37,1,0,0,0,53,41,1,0,0,0,53,48,
        1,0,0,0,53,52,1,0,0,0,54,63,1,0,0,0,55,56,10,7,0,0,56,57,5,7,0,0,
        57,62,3,4,2,8,58,59,10,6,0,0,59,60,5,8,0,0,60,62,3,4,2,7,61,55,1,
        0,0,0,61,58,1,0,0,0,62,65,1,0,0,0,63,61,1,0,0,0,63,64,1,0,0,0,64,
        5,1,0,0,0,65,63,1,0,0,0,66,67,7,0,0,0,67,7,1,0,0,0,68,69,5,14,0,
        0,69,74,3,6,3,0,70,71,5,15,0,0,71,73,3,6,3,0,72,70,1,0,0,0,73,76,
        1,0,0,0,74,72,1,0,0,0,74,75,1,0,0,0,75,77,1,0,0,0,76,74,1,0,0,0,
        77,78,5,16,0,0,78,9,1,0,0,0,79,84,3,12,6,0,80,81,5,15,0,0,81,83,
        3,12,6,0,82,80,1,0,0,0,83,86,1,0,0,0,84,82,1,0,0,0,84,85,1,0,0,0,
        85,11,1,0,0,0,86,84,1,0,0,0,87,88,5,17,0,0,88,99,5,25,0,0,89,90,
        5,18,0,0,90,91,5,26,0,0,91,99,5,24,0,0,92,93,5,19,0,0,93,99,5,25,
        0,0,94,99,5,20,0,0,95,99,5,21,0,0,96,97,5,22,0,0,97,99,5,25,0,0,
        98,87,1,0,0,0,98,89,1,0,0,0,98,92,1,0,0,0,98,94,1,0,0,0,98,95,1,
        0,0,0,98,96,1,0,0,0,99,13,1,0,0,0,8,17,43,53,61,63,74,84,98
    ]

class MDLParser ( Parser ):

    grammarFileName = "MDL.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'rule'", "':'", "'when'", "'then'", "';'", 
                     "'not'", "'and'", "'or'", "'is'", "'empty'", "'in'", 
                     "'('", "')'", "'['", "','", "']'", "'set_level'", "'set'", 
                     "'decide'", "'stop_discussion'", "'save_results'", 
                     "'reject'" ]

    symbolicNames = [ "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "CMP", "NUMBER", 
                      "STRING", "ID", "COMMENT", "WS", "ERROR_CHAR" ]

    RULE_program = 0
    RULE_ruleDecl = 1
    RULE_expr = 2
    RULE_operand = 3
    RULE_valueList = 4
    RULE_actionList = 5
    RULE_action = 6

    ruleNames =  [ "program", "ruleDecl", "expr", "operand", "valueList", 
                   "actionList", "action" ]

    EOF = Token.EOF
    T__0=1
    T__1=2
    T__2=3
    T__3=4
    T__4=5
    T__5=6
    T__6=7
    T__7=8
    T__8=9
    T__9=10
    T__10=11
    T__11=12
    T__12=13
    T__13=14
    T__14=15
    T__15=16
    T__16=17
    T__17=18
    T__18=19
    T__19=20
    T__20=21
    T__21=22
    CMP=23
    NUMBER=24
    STRING=25
    ID=26
    COMMENT=27
    WS=28
    ERROR_CHAR=29

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.2")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class ProgramContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def EOF(self):
            return self.getToken(MDLParser.EOF, 0)

        def ruleDecl(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MDLParser.RuleDeclContext)
            else:
                return self.getTypedRuleContext(MDLParser.RuleDeclContext,i)


        def getRuleIndex(self):
            return MDLParser.RULE_program

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitProgram" ):
                return visitor.visitProgram(self)
            else:
                return visitor.visitChildren(self)




    def program(self):

        localctx = MDLParser.ProgramContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_program)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 15 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 14
                self.ruleDecl()
                self.state = 17 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not (_la==1):
                    break

            self.state = 19
            self.match(MDLParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class RuleDeclContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(MDLParser.ID, 0)

        def expr(self):
            return self.getTypedRuleContext(MDLParser.ExprContext,0)


        def actionList(self):
            return self.getTypedRuleContext(MDLParser.ActionListContext,0)


        def getRuleIndex(self):
            return MDLParser.RULE_ruleDecl

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitRuleDecl" ):
                return visitor.visitRuleDecl(self)
            else:
                return visitor.visitChildren(self)




    def ruleDecl(self):

        localctx = MDLParser.RuleDeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_ruleDecl)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 21
            self.match(MDLParser.T__0)
            self.state = 22
            self.match(MDLParser.ID)
            self.state = 23
            self.match(MDLParser.T__1)
            self.state = 24
            self.match(MDLParser.T__2)
            self.state = 25
            self.expr(0)
            self.state = 26
            self.match(MDLParser.T__3)
            self.state = 27
            self.actionList()
            self.state = 28
            self.match(MDLParser.T__4)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return MDLParser.RULE_expr

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)


    class AndExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MDLParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MDLParser.ExprContext)
            else:
                return self.getTypedRuleContext(MDLParser.ExprContext,i)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAndExpr" ):
                return visitor.visitAndExpr(self)
            else:
                return visitor.visitChildren(self)


    class BoolExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MDLParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def operand(self):
            return self.getTypedRuleContext(MDLParser.OperandContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitBoolExpr" ):
                return visitor.visitBoolExpr(self)
            else:
                return visitor.visitChildren(self)


    class CompareExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MDLParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def operand(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MDLParser.OperandContext)
            else:
                return self.getTypedRuleContext(MDLParser.OperandContext,i)

        def CMP(self):
            return self.getToken(MDLParser.CMP, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCompareExpr" ):
                return visitor.visitCompareExpr(self)
            else:
                return visitor.visitChildren(self)


    class EmptyExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MDLParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def operand(self):
            return self.getTypedRuleContext(MDLParser.OperandContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitEmptyExpr" ):
                return visitor.visitEmptyExpr(self)
            else:
                return visitor.visitChildren(self)


    class NotExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MDLParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self):
            return self.getTypedRuleContext(MDLParser.ExprContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitNotExpr" ):
                return visitor.visitNotExpr(self)
            else:
                return visitor.visitChildren(self)


    class InExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MDLParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def operand(self):
            return self.getTypedRuleContext(MDLParser.OperandContext,0)

        def valueList(self):
            return self.getTypedRuleContext(MDLParser.ValueListContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInExpr" ):
                return visitor.visitInExpr(self)
            else:
                return visitor.visitChildren(self)


    class ParenExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MDLParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self):
            return self.getTypedRuleContext(MDLParser.ExprContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitParenExpr" ):
                return visitor.visitParenExpr(self)
            else:
                return visitor.visitChildren(self)


    class OrExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MDLParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MDLParser.ExprContext)
            else:
                return self.getTypedRuleContext(MDLParser.ExprContext,i)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitOrExpr" ):
                return visitor.visitOrExpr(self)
            else:
                return visitor.visitChildren(self)



    def expr(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = MDLParser.ExprContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 4
        self.enterRecursionRule(localctx, 4, self.RULE_expr, _p)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 53
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,2,self._ctx)
            if la_ == 1:
                localctx = MDLParser.NotExprContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx

                self.state = 31
                self.match(MDLParser.T__5)
                self.state = 32
                self.expr(8)
                pass

            elif la_ == 2:
                localctx = MDLParser.CompareExprContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 33
                self.operand()
                self.state = 34
                self.match(MDLParser.CMP)
                self.state = 35
                self.operand()
                pass

            elif la_ == 3:
                localctx = MDLParser.EmptyExprContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 37
                self.operand()
                self.state = 38
                self.match(MDLParser.T__8)
                self.state = 39
                self.match(MDLParser.T__9)
                pass

            elif la_ == 4:
                localctx = MDLParser.InExprContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 41
                self.operand()
                self.state = 43
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==6:
                    self.state = 42
                    self.match(MDLParser.T__5)


                self.state = 45
                self.match(MDLParser.T__10)
                self.state = 46
                self.valueList()
                pass

            elif la_ == 5:
                localctx = MDLParser.ParenExprContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 48
                self.match(MDLParser.T__11)
                self.state = 49
                self.expr(0)
                self.state = 50
                self.match(MDLParser.T__12)
                pass

            elif la_ == 6:
                localctx = MDLParser.BoolExprContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 52
                self.operand()
                pass


            self._ctx.stop = self._input.LT(-1)
            self.state = 63
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,4,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    self.state = 61
                    self._errHandler.sync(self)
                    la_ = self._interp.adaptivePredict(self._input,3,self._ctx)
                    if la_ == 1:
                        localctx = MDLParser.AndExprContext(self, MDLParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 55
                        if not self.precpred(self._ctx, 7):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 7)")
                        self.state = 56
                        self.match(MDLParser.T__6)
                        self.state = 57
                        self.expr(8)
                        pass

                    elif la_ == 2:
                        localctx = MDLParser.OrExprContext(self, MDLParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 58
                        if not self.precpred(self._ctx, 6):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 6)")
                        self.state = 59
                        self.match(MDLParser.T__7)
                        self.state = 60
                        self.expr(7)
                        pass

             
                self.state = 65
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,4,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class OperandContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(MDLParser.ID, 0)

        def NUMBER(self):
            return self.getToken(MDLParser.NUMBER, 0)

        def STRING(self):
            return self.getToken(MDLParser.STRING, 0)

        def getRuleIndex(self):
            return MDLParser.RULE_operand

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitOperand" ):
                return visitor.visitOperand(self)
            else:
                return visitor.visitChildren(self)




    def operand(self):

        localctx = MDLParser.OperandContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_operand)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 66
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 117440512) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ValueListContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def operand(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MDLParser.OperandContext)
            else:
                return self.getTypedRuleContext(MDLParser.OperandContext,i)


        def getRuleIndex(self):
            return MDLParser.RULE_valueList

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitValueList" ):
                return visitor.visitValueList(self)
            else:
                return visitor.visitChildren(self)




    def valueList(self):

        localctx = MDLParser.ValueListContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_valueList)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 68
            self.match(MDLParser.T__13)
            self.state = 69
            self.operand()
            self.state = 74
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==15:
                self.state = 70
                self.match(MDLParser.T__14)
                self.state = 71
                self.operand()
                self.state = 76
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 77
            self.match(MDLParser.T__15)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ActionListContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def action(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MDLParser.ActionContext)
            else:
                return self.getTypedRuleContext(MDLParser.ActionContext,i)


        def getRuleIndex(self):
            return MDLParser.RULE_actionList

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitActionList" ):
                return visitor.visitActionList(self)
            else:
                return visitor.visitChildren(self)




    def actionList(self):

        localctx = MDLParser.ActionListContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_actionList)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 79
            self.action()
            self.state = 84
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==15:
                self.state = 80
                self.match(MDLParser.T__14)
                self.state = 81
                self.action()
                self.state = 86
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ActionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return MDLParser.RULE_action

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class RejectActionContext(ActionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MDLParser.ActionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def STRING(self):
            return self.getToken(MDLParser.STRING, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitRejectAction" ):
                return visitor.visitRejectAction(self)
            else:
                return visitor.visitChildren(self)


    class SaveActionContext(ActionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MDLParser.ActionContext
            super().__init__(parser)
            self.copyFrom(ctx)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSaveAction" ):
                return visitor.visitSaveAction(self)
            else:
                return visitor.visitChildren(self)


    class SetActionContext(ActionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MDLParser.ActionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ID(self):
            return self.getToken(MDLParser.ID, 0)
        def NUMBER(self):
            return self.getToken(MDLParser.NUMBER, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSetAction" ):
                return visitor.visitSetAction(self)
            else:
                return visitor.visitChildren(self)


    class SetLevelActionContext(ActionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MDLParser.ActionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def STRING(self):
            return self.getToken(MDLParser.STRING, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSetLevelAction" ):
                return visitor.visitSetLevelAction(self)
            else:
                return visitor.visitChildren(self)


    class StopActionContext(ActionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MDLParser.ActionContext
            super().__init__(parser)
            self.copyFrom(ctx)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStopAction" ):
                return visitor.visitStopAction(self)
            else:
                return visitor.visitChildren(self)


    class DecideActionContext(ActionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MDLParser.ActionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def STRING(self):
            return self.getToken(MDLParser.STRING, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDecideAction" ):
                return visitor.visitDecideAction(self)
            else:
                return visitor.visitChildren(self)



    def action(self):

        localctx = MDLParser.ActionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_action)
        try:
            self.state = 98
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [17]:
                localctx = MDLParser.SetLevelActionContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 87
                self.match(MDLParser.T__16)
                self.state = 88
                self.match(MDLParser.STRING)
                pass
            elif token in [18]:
                localctx = MDLParser.SetActionContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 89
                self.match(MDLParser.T__17)
                self.state = 90
                self.match(MDLParser.ID)
                self.state = 91
                self.match(MDLParser.NUMBER)
                pass
            elif token in [19]:
                localctx = MDLParser.DecideActionContext(self, localctx)
                self.enterOuterAlt(localctx, 3)
                self.state = 92
                self.match(MDLParser.T__18)
                self.state = 93
                self.match(MDLParser.STRING)
                pass
            elif token in [20]:
                localctx = MDLParser.StopActionContext(self, localctx)
                self.enterOuterAlt(localctx, 4)
                self.state = 94
                self.match(MDLParser.T__19)
                pass
            elif token in [21]:
                localctx = MDLParser.SaveActionContext(self, localctx)
                self.enterOuterAlt(localctx, 5)
                self.state = 95
                self.match(MDLParser.T__20)
                pass
            elif token in [22]:
                localctx = MDLParser.RejectActionContext(self, localctx)
                self.enterOuterAlt(localctx, 6)
                self.state = 96
                self.match(MDLParser.T__21)
                self.state = 97
                self.match(MDLParser.STRING)
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx



    def sempred(self, localctx:RuleContext, ruleIndex:int, predIndex:int):
        if self._predicates == None:
            self._predicates = dict()
        self._predicates[2] = self.expr_sempred
        pred = self._predicates.get(ruleIndex, None)
        if pred is None:
            raise Exception("No predicate with index:" + str(ruleIndex))
        else:
            return pred(localctx, predIndex)

    def expr_sempred(self, localctx:ExprContext, predIndex:int):
            if predIndex == 0:
                return self.precpred(self._ctx, 7)
         

            if predIndex == 1:
                return self.precpred(self._ctx, 6)
         




