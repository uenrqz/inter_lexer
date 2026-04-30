"""
ast_nodes.py - Definición de nodos del Árbol de Sintaxis Abstracta (AST)
"""

from dataclasses import dataclass, field
from typing import List, Optional, Any


@dataclass
class ASTNode:
    """Clase base para todos los nodos del AST"""
    node_type: str
    children: List['ASTNode'] = field(default_factory=list)
    value: Optional[Any] = None
    line: int = 0
    column: int = 0
    
    def __repr__(self) -> str:
        if self.value:
            return f"<{self.node_type}: {self.value}>"
        return f"<{self.node_type}>"


@dataclass
class Program(ASTNode):
    def __init__(self, statements: List[ASTNode] = None):
        super().__init__("Programa")
        self.children = statements or []


@dataclass
class Declaration(ASTNode):
    def __init__(self, name: str, value: ASTNode, dtype: Optional[str] = None):
        super().__init__("Declaración")
        self.name = name
        self.value = value
        self.dtype = dtype
        self.children = [value]


@dataclass
class Assignment(ASTNode):
    def __init__(self, name: str, value: ASTNode):
        super().__init__("Asignación")
        self.name = name
        self.value = value
        self.children = [value]


@dataclass
class BinaryOp(ASTNode):
    def __init__(self, op: str, left: ASTNode, right: ASTNode):
        super().__init__("OperaciónBinaria")
        self.operator = op
        self.left = left
        self.right = right
        self.children = [left, right]


@dataclass
class UnaryOp(ASTNode):
    def __init__(self, op: str, operand: ASTNode):
        super().__init__("OperaciónUnaria")
        self.operator = op
        self.operand = operand
        self.children = [operand]


@dataclass
class Identifier(ASTNode):
    def __init__(self, name: str):
        super().__init__("Identificador")
        self.name = name
        self.value = name


@dataclass
class Number(ASTNode):
    def __init__(self, value: int):
        super().__init__("Número")
        self.value = value


@dataclass
class String(ASTNode):
    def __init__(self, value: str):
        super().__init__("Cadena")
        self.value = value


@dataclass
class IfStatement(ASTNode):
    def __init__(self, condition: ASTNode, then_block: List[ASTNode], 
                 else_block: Optional[List[ASTNode]] = None):
        super().__init__("Condicional")
        self.condition = condition
        self.then_block = then_block
        self.else_block = else_block or []
        self.children = [condition] + then_block + self.else_block


@dataclass
class WhileLoop(ASTNode):
    def __init__(self, condition: ASTNode, body: List[ASTNode]):
        super().__init__("Bucle-Mientras")
        self.condition = condition
        self.body = body
        self.children = [condition] + body


@dataclass
class ForLoop(ASTNode):
    def __init__(self, init: ASTNode, condition: ASTNode, 
                 update: ASTNode, body: List[ASTNode]):
        super().__init__("Bucle-Para")
        self.init = init
        self.condition = condition
        self.update = update
        self.body = body
        self.children = [init, condition, update] + body


@dataclass
class InfiniteLoop(ASTNode):
    def __init__(self, body: List[ASTNode]):
        super().__init__("Bucle-Infinito")
        self.body = body
        self.children = body


@dataclass
class PrintStatement(ASTNode):
    def __init__(self, expression: ASTNode):
        super().__init__("Transmitir")
        self.expression = expression
        self.children = [expression]


@dataclass
class InputStatement(ASTNode):
    def __init__(self, variable: str):
        super().__init__("Señal")
        self.variable = variable
        self.value = variable


@dataclass
class ReturnStatement(ASTNode):
    def __init__(self, value: Optional[ASTNode] = None):
        super().__init__("Retorno")
        self.return_value = value
        self.children = [value] if value else []


@dataclass
class FunctionDeclaration(ASTNode):
    def __init__(self, name: str, params: List[str], body: List[ASTNode]):
        super().__init__("FunciónMisión")
        self.name = name
        self.parameters = params
        self.body = body
        self.children = body


@dataclass
class FunctionCall(ASTNode):
    def __init__(self, name: str, args: List[ASTNode]):
        super().__init__("LlamadaFunción")
        self.name = name
        self.arguments = args
        self.children = args


@dataclass
class BreakStatement(ASTNode):
    def __init__(self):
        super().__init__("Quiebre")


@dataclass
class SwitchStatement(ASTNode):
    def __init__(self, expr: ASTNode, cases: List['CaseStatement']):
        super().__init__("Intercambiador")
        self.expression = expr
        self.cases = cases
        self.children = [expr] + cases


@dataclass
class CaseStatement(ASTNode):
    def __init__(self, condition: ASTNode, body: List[ASTNode]):
        super().__init__("Caso")
        self.condition = condition
        self.body = body
        self.children = [condition] + body
