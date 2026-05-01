"""
interpreter.py - Ejecutor simple para el AST de Inter_Lexer
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, List, Optional

from .ast_nodes import (
    ASTNode, Program, Declaration, Assignment, BinaryOp, UnaryOp,
    IfStatement, WhileLoop, ForLoop, InfiniteLoop, PrintStatement,
    InputStatement, FunctionDeclaration, FunctionCall, ReturnStatement,
    BreakStatement, Identifier, Number, String
)


class ExecutionError(Exception):
    """Error en tiempo de ejecución."""


@dataclass
class ReturnSignal(Exception):
    value: Any = None


class BreakSignal(Exception):
    pass


class Interpreter:
    """Ejecuta un AST y recolecta la salida de `TRANSMITIR`."""

    def __init__(self):
        self.scopes: List[Dict[str, Any]] = [{}]
        self.functions: Dict[str, FunctionDeclaration] = {}
        self.outputs: List[str] = []

    def execute(self, ast: ASTNode) -> List[str]:
        self.scopes = [{}]
        self.functions = {}
        self.outputs = []
        self._visit(ast)
        return self.outputs

    def _visit(self, node: Optional[ASTNode]) -> Any:
        if node is None:
            return None

        if isinstance(node, Program):
            return self._visit_program(node)
        if isinstance(node, Declaration):
            return self._visit_declaration(node)
        if isinstance(node, Assignment):
            return self._visit_assignment(node)
        if isinstance(node, BinaryOp):
            return self._visit_binary_op(node)
        if isinstance(node, UnaryOp):
            return self._visit_unary_op(node)
        if isinstance(node, IfStatement):
            return self._visit_if_statement(node)
        if isinstance(node, WhileLoop):
            return self._visit_while_loop(node)
        if isinstance(node, ForLoop):
            return self._visit_for_loop(node)
        if isinstance(node, InfiniteLoop):
            return self._visit_infinite_loop(node)
        if isinstance(node, PrintStatement):
            return self._visit_print_statement(node)
        if isinstance(node, InputStatement):
            return self._visit_input_statement(node)
        if isinstance(node, FunctionDeclaration):
            return self._visit_function_declaration(node)
        if isinstance(node, FunctionCall):
            return self._visit_function_call(node)
        if isinstance(node, ReturnStatement):
            return self._visit_return_statement(node)
        if isinstance(node, BreakStatement):
            raise BreakSignal()
        if isinstance(node, Identifier):
            return self._get_variable(node.name)
        if isinstance(node, Number):
            return node.value
        if isinstance(node, String):
            return node.value

        raise ExecutionError(f"Nodo no soportado: {type(node).__name__}")

    def _visit_program(self, node: Program) -> None:
        for statement in node.children:
            self._visit(statement)

    def _visit_declaration(self, node: Declaration) -> Any:
        value = self._visit(node.value)
        self._declare_variable(node.name, value)
        return value

    def _visit_assignment(self, node: Assignment) -> Any:
        value = self._visit(node.value)
        self._set_variable(node.name, value)
        return value

    def _visit_binary_op(self, node: BinaryOp) -> Any:
        left = self._visit(node.left)
        right = self._visit(node.right)
        operator = node.operator

        if operator == "+":
            return left + right
        if operator == "-":
            return left - right
        if operator == "*":
            return left * right
        if operator == "/":
            if right == 0:
                raise ExecutionError("División entre cero")
            return left / right
        if operator == ">":
            return left > right
        if operator == "<":
            return left < right
        if operator == ">=":
            return left >= right
        if operator == "<=":
            return left <= right
        if operator == "=":
            return left == right
        if operator == "<>":
            return left != right
        if operator == "&&":
            return self._is_truthy(left) and self._is_truthy(right)
        if operator == "||":
            return self._is_truthy(left) or self._is_truthy(right)

        raise ExecutionError(f"Operador no soportado: {operator}")

    def _visit_unary_op(self, node: UnaryOp) -> Any:
        operand = self._visit(node.operand)
        if node.operator == "+":
            return +operand
        if node.operator == "-":
            return -operand
        raise ExecutionError(f"Operador unario no soportado: {node.operator}")

    def _visit_if_statement(self, node: IfStatement) -> None:
        if self._is_truthy(self._visit(node.condition)):
            self._execute_block(node.then_block)
        elif node.else_block:
            self._execute_block(node.else_block)

    def _visit_while_loop(self, node: WhileLoop) -> None:
        while self._is_truthy(self._visit(node.condition)):
            try:
                self._execute_block(node.body)
            except BreakSignal:
                break

    def _visit_for_loop(self, node: ForLoop) -> None:
        self._enter_scope()
        try:
            self._visit(node.init)
            while self._is_truthy(self._visit(node.condition)):
                try:
                    self._execute_block(node.body)
                except BreakSignal:
                    break
                self._visit(node.update)
        finally:
            self._exit_scope()

    def _visit_infinite_loop(self, node: InfiniteLoop) -> None:
        while True:
            try:
                self._execute_block(node.body)
            except BreakSignal:
                break

    def _visit_print_statement(self, node: PrintStatement) -> None:
        value = self._visit(node.expression)
        self.outputs.append(self._format_value(value))

    def _visit_input_statement(self, node: InputStatement) -> Any:
        value = input()
        self._set_variable(node.variable, value)
        return value

    def _visit_function_declaration(self, node: FunctionDeclaration) -> None:
        self.functions[node.name] = node

    def _visit_function_call(self, node: FunctionCall) -> Any:
        function_node = self.functions.get(node.name)
        if not function_node:
            raise ExecutionError(f"Función no definida: {node.name}")

        args = [self._visit(arg) for arg in node.arguments]
        self._enter_scope()
        try:
            for index, param in enumerate(function_node.parameters):
                value = args[index] if index < len(args) else None
                self._declare_variable(param, value)

            try:
                self._execute_block(function_node.body)
            except ReturnSignal as signal:
                return signal.value
        finally:
            self._exit_scope()

        return None

    def _visit_return_statement(self, node: ReturnStatement) -> None:
        value = self._visit(node.return_value) if node.return_value else None
        raise ReturnSignal(value)

    def _execute_block(self, statements: List[ASTNode]) -> None:
        self._enter_scope()
        try:
            for statement in statements:
                self._visit(statement)
        finally:
            self._exit_scope()

    def _enter_scope(self) -> None:
        self.scopes.append({})

    def _exit_scope(self) -> None:
        if len(self.scopes) > 1:
            self.scopes.pop()

    def _declare_variable(self, name: str, value: Any) -> None:
        self.scopes[-1][name] = value

    def _set_variable(self, name: str, value: Any) -> None:
        for scope in reversed(self.scopes):
            if name in scope:
                scope[name] = value
                return

        self.scopes[-1][name] = value

    def _get_variable(self, name: str) -> Any:
        for scope in reversed(self.scopes):
            if name in scope:
                return scope[name]

        raise ExecutionError(f"Variable no definida: {name}")

    def _is_truthy(self, value: Any) -> bool:
        return bool(value)

    def _format_value(self, value: Any) -> str:
        if isinstance(value, bool):
            return "verdadero" if value else "falso"
        if isinstance(value, float) and value.is_integer():
            return str(int(value))
        return str(value)