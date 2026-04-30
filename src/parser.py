"""
parser.py - Analizador Sintáctico Recursivo Descendente
"""

from typing import List, Optional
from .tokens import Token, TokenType
from .ast_nodes import *


class ParseError(Exception):
    def __init__(self, message: str, token: Optional[Token] = None):
        self.message = message
        self.token = token
        super().__init__(f"Error sintáctico: {message}")


class Parser:
    def __init__(self, tokens: List[Token]):
        self.tokens = tokens
        self.pos = 0
        self.errors = []
    
    def peek(self, offset: int = 0) -> Optional[Token]:
        idx = self.pos + offset
        if idx < len(self.tokens):
            return self.tokens[idx]
        return None
    
    def consume(self, expected: Optional[str] = None) -> Token:
        if self.pos >= len(self.tokens):
            raise ParseError("Fin inesperado de entrada")
        
        token = self.tokens[self.pos]
        if expected and token.lexeme != expected:
            raise ParseError(f"Se esperaba '{expected}', se encontró '{token.lexeme}'")
        
        self.pos += 1
        return token
    
    def match(self, *lexemes) -> bool:
        token = self.peek()
        if not token:
            return False
        return token.lexeme in lexemes
    
    def parse(self) -> Program:
        try:
            statements = []
            while self.peek() and self.peek().type.name != "END":
                stmt = self.parse_statement()
                if stmt:
                    statements.append(stmt)
            return Program(statements)
        except ParseError as e:
            self.errors.append(e)
            return Program([])
    
    def parse_statement(self) -> Optional[ASTNode]:
        token = self.peek()
        if not token:
            return None
        
        if token.lexeme == "NAVE":
            return self.parse_declaration()
        elif token.lexeme == "PUERTA":
            return self.parse_if_statement()
        elif token.lexeme == "ORBITA":
            return self.parse_while_loop()
        elif token.lexeme == "RUTA":
            return self.parse_for_loop()
        elif token.lexeme == "INFINITO":
            return self.parse_infinite_loop()
        elif token.lexeme == "TRANSMITIR":
            return self.parse_print_statement()
        elif token.lexeme == "SEÑAL":
            return self.parse_input_statement()
        elif token.lexeme in ["VOLVER", "AGUJERO"]:
            return self.parse_return_statement()
        elif token.lexeme == "HORIZONTE":
            self.consume("HORIZONTE")
            self.consume(";")
            return BreakStatement()
        elif token.lexeme == "MISION":
            return self.parse_function_declaration()
        elif token.type == TokenType.IDENTIFIER:
            return self.parse_assignment()
        
        self.consume()
        return None
    
    def parse_declaration(self) -> Declaration:
        self.consume("NAVE")
        name = self.consume().lexeme
        self.consume(":=")
        expr = self.parse_expression()
        self.consume(";")
        return Declaration(name, expr)
    
    def parse_assignment(self) -> Assignment:
        name = self.consume().lexeme
        self.consume(":=")
        expr = self.parse_expression()
        self.consume(";")
        return Assignment(name, expr)
    
    def parse_if_statement(self) -> IfStatement:
        self.consume("PUERTA")
        self.consume("(")
        condition = self.parse_expression()
        self.consume(")")
        self.consume("{")
        then_block = self.parse_block()
        self.consume("}")
        
        else_block = []
        if self.match("CAMINO"):
            self.consume("CAMINO")
            self.consume("{")
            else_block = self.parse_block()
            self.consume("}")
        
        return IfStatement(condition, then_block, else_block)
    
    def parse_while_loop(self) -> WhileLoop:
        self.consume("ORBITA")
        self.consume("(")
        condition = self.parse_expression()
        self.consume(")")
        self.consume("{")
        body = self.parse_block()
        self.consume("}")
        return WhileLoop(condition, body)
    
    def parse_for_loop(self) -> ForLoop:
        self.consume("RUTA")
        self.consume("(")
        init_name = self.consume().lexeme
        self.consume(":=")
        init_value = self.parse_expression()
        init = Assignment(init_name, init_value)
        self.consume(";")
        
        condition = self.parse_expression()
        self.consume(";")
        
        update_name = self.consume().lexeme
        self.consume(":=")
        update_value = self.parse_expression()
        update = Assignment(update_name, update_value)
        self.consume(")")
        self.consume("{")
        body = self.parse_block()
        self.consume("}")
        return ForLoop(init, condition, update, body)
    
    def parse_infinite_loop(self) -> InfiniteLoop:
        self.consume("INFINITO")
        self.consume("{")
        body = self.parse_block()
        self.consume("}")
        return InfiniteLoop(body)
    
    def parse_print_statement(self) -> PrintStatement:
        self.consume("TRANSMITIR")
        self.consume("(")
        expr = self.parse_expression()
        self.consume(")")
        self.consume(";")
        return PrintStatement(expr)
    
    def parse_input_statement(self) -> InputStatement:
        self.consume("SEÑAL")
        self.consume("(")
        var = self.consume().lexeme
        self.consume(")")
        self.consume(";")
        return InputStatement(var)
    
    def parse_return_statement(self) -> ReturnStatement:
        if self.match("AGUJERO"):
            self.consume("AGUJERO")
            self.consume(";")
            return ReturnStatement()
        
        self.consume("VOLVER")
        if self.match(";"):
            self.consume(";")
            return ReturnStatement()
        
        expr = self.parse_expression()
        self.consume(";")
        return ReturnStatement(expr)
    
    def parse_function_declaration(self) -> FunctionDeclaration:
        self.consume("MISION")
        name = self.consume().lexeme
        self.consume("(")
        
        params = []
        if not self.match(")"):
            params.append(self.consume().lexeme)
            while self.match(","):
                self.consume(",")
                params.append(self.consume().lexeme)
        
        self.consume(")")
        self.consume("{")
        body = self.parse_block()
        self.consume("}")
        return FunctionDeclaration(name, params, body)
    
    def parse_block(self) -> List[ASTNode]:
        statements = []
        while self.peek() and not self.match("}"):
            stmt = self.parse_statement()
            if stmt:
                statements.append(stmt)
        return statements
    
    def parse_expression(self) -> ASTNode:
        return self.parse_logical_or()
    
    def parse_logical_or(self) -> ASTNode:
        left = self.parse_logical_and()
        while self.match("||"):
            op = self.consume().lexeme
            right = self.parse_logical_and()
            left = BinaryOp(op, left, right)
        return left
    
    def parse_logical_and(self) -> ASTNode:
        left = self.parse_relational()
        while self.match("&&"):
            op = self.consume().lexeme
            right = self.parse_relational()
            left = BinaryOp(op, left, right)
        return left
    
    def parse_relational(self) -> ASTNode:
        left = self.parse_additive()
        while self.match(">", "<", ">=", "<=", "=", "<>"):
            op = self.consume().lexeme
            right = self.parse_additive()
            left = BinaryOp(op, left, right)
        return left
    
    def parse_additive(self) -> ASTNode:
        left = self.parse_multiplicative()
        while self.match("+", "-"):
            op = self.consume().lexeme
            right = self.parse_multiplicative()
            left = BinaryOp(op, left, right)
        return left
    
    def parse_multiplicative(self) -> ASTNode:
        left = self.parse_unary()
        while self.match("*", "/"):
            op = self.consume().lexeme
            right = self.parse_unary()
            left = BinaryOp(op, left, right)
        return left
    
    def parse_unary(self) -> ASTNode:
        if self.match("+", "-"):
            op = self.consume().lexeme
            expr = self.parse_unary()
            return UnaryOp(op, expr)
        return self.parse_primary()
    
    def parse_primary(self) -> ASTNode:
        token = self.peek()
        if not token:
            raise ParseError("Fin inesperado")
        
        if token.type == TokenType.NUMBER:
            self.consume()
            return Number(token.number_value)
        
        if token.type == TokenType.STRING:
            self.consume()
            return String(token.lexeme)
        
        if token.type == TokenType.IDENTIFIER:
            name = self.consume().lexeme
            if self.match("("):
                self.consume("(")
                args = []
                if not self.match(")"):
                    args.append(self.parse_expression())
                    while self.match(","):
                        self.consume(",")
                        args.append(self.parse_expression())
                self.consume(")")
                return FunctionCall(name, args)
            return Identifier(name)
        
        if self.match("("):
            self.consume("(")
            expr = self.parse_expression()
            self.consume(")")
            return expr
        
        raise ParseError(f"Token inesperado: {token.lexeme}")
