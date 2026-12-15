// MDL: a little language that describes how MDAgents runs
grammar MDL;

program    : ruleDecl+ EOF ;
ruleDecl   : 'rule' ID ':' 'when' expr 'then' actionList ';' ;

expr       : 'not' expr                      # NotExpr
           | expr 'and' expr                 # AndExpr
           | expr 'or' expr                  # OrExpr
           | operand CMP operand             # CompareExpr
           | operand 'is' 'empty'            # EmptyExpr
           | operand 'not'? 'in' valueList   # InExpr
           | '(' expr ')'                    # ParenExpr
           | operand                         # BoolExpr
           ;

operand    : ID | NUMBER | STRING ;
valueList  : '[' operand (',' operand)* ']' ;
actionList : action (',' action)* ;

action     : 'set_level' STRING              # SetLevelAction
           | 'set' ID NUMBER                 # SetAction
           | 'decide' STRING                 # DecideAction
           | 'stop_discussion'               # StopAction
           | 'save_results'                  # SaveAction
           | 'reject' STRING                 # RejectAction
           ;

CMP        : '==' | '!=' | '>=' | '<=' | '>' | '<' ;
NUMBER     : [0-9]+ ('.' [0-9]+)? ;
STRING     : '"' (~["\r\n])* '"' ;
ID         : [a-zA-Z_] [a-zA-Z_0-9]* ;
COMMENT    : '#' ~[\r\n]* -> skip ;
WS         : [ \t\r\n]+ -> skip ;
ERROR_CHAR : . ;