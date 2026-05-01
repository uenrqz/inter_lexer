"""
semantic_analyzer.py - Analizador Semántico
Parte del compilador Inter_Lexer - Análisis Semántico
Realiza validaciones de tipos, scopes y uso de variables
"""

from typing import Optional, List
from src.ast_nodes import (
    ASTNode, Program, Declaration, Assignment, BinaryOp, UnaryOp,
    IfStatement, WhileLoop, ForLoop, InfiniteLoop, PrintStatement,
    InputStatement, FunctionDeclaration, FunctionCall, ReturnStatement,
    BreakStatement, Identifier, Number, String
)
from src.semantic_types import DataType, TypeInference, TypeCompatibility, TypePrinter
from src.semantic_errors import SemanticErrorTable, SemanticErrorCode
from src.symbol_table import SymbolTable, SymbolKind
from src.tokens import RESERVED_WORDS


class SemanticAnalyzer:
    """
    Analizador semántico que realiza validaciones sobre el AST.
    Utiliza visitor pattern para procesar cada tipo de nodo.
    """
    
    def __init__(self):
        self.symbol_table = SymbolTable()
        self.error_table = SemanticErrorTable()
        self.current_type: Optional[DataType] = None  # Tipo de última expresión evaluada
    
    def analyze(self, ast: ASTNode) -> SemanticErrorTable:
        """
        Analiza el AST y retorna tabla de errores
        """
        self.error_table.clear()
        self.symbol_table.clear()
        
        self._visit(ast)
        
        return self.error_table
    
    def _visit(self, node: ASTNode) -> Optional[DataType]:
        """
        Dispatcher que llama al método apropiado según el tipo de nodo.
        Retorna el tipo de dato del nodo evaluado.
        """
        if isinstance(node, Program):
            return self._visit_program(node)
        elif isinstance(node, Declaration):
            return self._visit_declaration(node)
        elif isinstance(node, Assignment):
            return self._visit_assignment(node)
        elif isinstance(node, BinaryOp):
            return self._visit_binary_op(node)
        elif isinstance(node, UnaryOp):
            return self._visit_unary_op(node)
        elif isinstance(node, IfStatement):
            return self._visit_if_statement(node)
        elif isinstance(node, WhileLoop):
            return self._visit_while_loop(node)
        elif isinstance(node, ForLoop):
            return self._visit_for_loop(node)
        elif isinstance(node, InfiniteLoop):
            return self._visit_infinite_loop(node)
        elif isinstance(node, PrintStatement):
            return self._visit_print_statement(node)
        elif isinstance(node, InputStatement):
            return self._visit_input_statement(node)
        elif isinstance(node, FunctionDeclaration):
            return self._visit_function_declaration(node)
        elif isinstance(node, FunctionCall):
            return self._visit_function_call(node)
        elif isinstance(node, ReturnStatement):
            return self._visit_return_statement(node)
        elif isinstance(node, BreakStatement):
            return self._visit_break_statement(node)
        elif isinstance(node, Identifier):
            return self._visit_identifier(node)
        elif isinstance(node, Number):
            return self._visit_number(node)
        elif isinstance(node, String):
            return self._visit_string(node)
        else:
            return None
    
    def _visit_program(self, node: Program) -> None:
        """Procesa un programa (lista de sentencias)"""
        for statement in node.children:
            self._visit(statement)
    
    def _visit_declaration(self, node: Declaration) -> None:
        """Procesa una declaración de variable"""
        # Obtener tipo del valor asignado
        value_type = self._visit(node.value)
        
        # Determinar tipo de variable
        var_type = DataType.INT  # Por defecto
        if value_type:
            var_type = value_type
        
        # Validar que no sea palabra reservada
        if node.name in RESERVED_WORDS:
            self.error_table.add_reserved_word_error(
                node.name, node.line, node.column
            )
            return
        
        # Validar no duplicación en scope actual
        if self.symbol_table.lookup_in_current_scope(node.name):
            self.error_table.add_duplicate_declaration(
                node.name, node.line, node.column
            )
            return
        
        # Declarar variable
        self.symbol_table.declare(
            node.name, var_type, SymbolKind.VARIABLE,
            node.line, node.column, is_initialized=True
        )
    
    def _visit_assignment(self, node: Assignment) -> None:
        """Procesa una asignación"""
        # Obtener tipo del valor asignado
        value_type = self._visit(node.value)

        # Permitir declaración implícita en la primera asignación
        var_symbol = self.symbol_table.lookup(node.name)
        if not var_symbol:
            inferred_type = value_type if value_type else DataType.UNKNOWN
            self.symbol_table.declare(
                node.name, inferred_type, SymbolKind.VARIABLE,
                node.line, node.column, is_initialized=True
            )
            return

        var_type = var_symbol.dtype if var_symbol else DataType.UNKNOWN
        
        # Validar compatibilidad de tipos
        if not TypeCompatibility.is_assignment_valid(var_type, value_type):
            context = f"{TypePrinter.format_type(var_type)} := {TypePrinter.format_type(value_type)}"
            self.error_table.add_type_mismatch(
                node.name, node.line, node.column, context
            )
            return
        
        # Marcar como inicializado
        self.symbol_table.mark_initialized(node.name)
    
    def _visit_binary_op(self, node: BinaryOp) -> Optional[DataType]:
        """Procesa una operación binaria y retorna su tipo"""
        left_type = self._visit(node.left)
        right_type = self._visit(node.right)
        
        if left_type is None or right_type is None:
            return DataType.UNKNOWN
        
        # Validar compatibilidad
        result_type = TypeCompatibility.get_operation_result_type(
            left_type, right_type, node.operator
        )
        
        if result_type is None:
            context = f"{TypePrinter.format_type(left_type)} {node.operator} {TypePrinter.format_type(right_type)}"
            # No agregamos a tabla de errores para expresiones, solo reportamos incompatibilidad
            return DataType.UNKNOWN
        
        return result_type
    
    def _visit_unary_op(self, node: UnaryOp) -> Optional[DataType]:
        """Procesa una operación unaria y retorna su tipo"""
        operand_type = self._visit(node.operand)
        
        if operand_type is None:
            return DataType.UNKNOWN
        
        result_type = TypeCompatibility.get_unary_operation_result_type(
            operand_type, node.operator
        )
        
        return result_type if result_type is not None else DataType.UNKNOWN
    
    def _visit_if_statement(self, node: IfStatement) -> None:
        """Procesa una sentencia condicional"""
        # Validar condición es booleana
        cond_type = self._visit(node.condition)
        if cond_type != DataType.BOOL and cond_type != DataType.UNKNOWN:
            # Solo warning, no error crítico
            pass
        
        # Procesar bloque then
        self.symbol_table.push_scope()
        for stmt in node.then_block:
            self._visit(stmt)
        self.symbol_table.pop_scope()
        
        # Procesar bloque else si existe
        if node.else_block:
            self.symbol_table.push_scope()
            for stmt in node.else_block:
                self._visit(stmt)
            self.symbol_table.pop_scope()
    
    def _visit_while_loop(self, node: WhileLoop) -> None:
        """Procesa un bucle while"""
        # Validar condición es booleana
        cond_type = self._visit(node.condition)
        
        # Procesar cuerpo del bucle
        self.symbol_table.push_scope()
        for stmt in node.body:
            self._visit(stmt)
        self.symbol_table.pop_scope()
    
    def _visit_for_loop(self, node: ForLoop) -> None:
        """Procesa un bucle for"""
        # Crear scope para el bucle
        self.symbol_table.push_scope()
        
        # Procesar inicialización
        if node.init:
            self._visit(node.init)
        
        # Procesar condición
        if node.condition:
            cond_type = self._visit(node.condition)
        
        # Procesar cuerpo
        for stmt in node.body:
            self._visit(stmt)
        
        # Procesar actualización
        if node.update:
            self._visit(node.update)
        
        self.symbol_table.pop_scope()
    
    def _visit_infinite_loop(self, node: InfiniteLoop) -> None:
        """Procesa un bucle infinito"""
        self.symbol_table.push_scope()
        for stmt in node.body:
            self._visit(stmt)
        self.symbol_table.pop_scope()
    
    def _visit_print_statement(self, node: PrintStatement) -> None:
        """Procesa una sentencia de impresión"""
        # Validar que expresión existe
        if node.expression:
            expr_type = self._visit(node.expression)
    
    def _visit_input_statement(self, node: InputStatement) -> None:
        """Procesa una sentencia de entrada"""
        # El input siempre devuelve un string
        pass
    
    def _visit_function_declaration(self, node: FunctionDeclaration) -> None:
        """Procesa una declaración de función"""
        # Validar que no sea palabra reservada
        if node.name in RESERVED_WORDS:
            self.error_table.add_reserved_word_error(
                node.name, node.line, node.column
            )
            return
        
        # Declarar función
        self.symbol_table.declare(
            node.name, DataType.VOID, SymbolKind.FUNCTION,
            node.line, node.column
        )
        
        # Procesar parámetros en nuevo scope
        self.symbol_table.push_scope()
        for param in node.parameters:
            self.symbol_table.declare(
                param, DataType.INT, SymbolKind.PARAMETER,
                node.line, node.column, is_initialized=True
            )
        
        # Procesar cuerpo
        for stmt in node.body:
            self._visit(stmt)
        
        self.symbol_table.pop_scope()
    
    def _visit_function_call(self, node: FunctionCall) -> Optional[DataType]:
        """Procesa una llamada a función"""
        # Validar que función existe
        if not self.symbol_table.exists(node.name):
            self.error_table.add_undefined_function(
                node.name, node.line, node.column
            )
            return DataType.UNKNOWN
        
        # Procesar argumentos
        for arg in node.arguments:
            self._visit(arg)
        
        return DataType.INT  # Por defecto, las funciones retornan algo
    
    def _visit_return_statement(self, node: ReturnStatement) -> None:
        """Procesa una sentencia return"""
        if node.value:
            self._visit(node.value)
    
    def _visit_break_statement(self, node: BreakStatement) -> None:
        """Procesa una sentencia break"""
        pass
    
    def _visit_identifier(self, node: Identifier) -> Optional[DataType]:
        """Procesa un identificador y retorna su tipo"""
        symbol = self.symbol_table.lookup(node.name)
        
        if not symbol:
            # No reportar error aquí, puede ser nombre de función
            return DataType.UNKNOWN
        
        # Validar que esté inicializado
        if not symbol.is_initialized:
            self.error_table.add_uninitialized_variable(
                node.name, node.line, node.column
            )
        
        return symbol.dtype
    
    def _visit_number(self, node: Number) -> DataType:
        """Procesa un número"""
        return DataType.INT
    
    def _visit_string(self, node: String) -> DataType:
        """Procesa una cadena"""
        return DataType.STRING
