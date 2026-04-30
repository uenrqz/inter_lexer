"""
semantic_types.py - Definición de tipos semánticos y reglas de compatibilidad
Parte del compilador Inter_Lexer - Análisis Semántico
"""

from enum import Enum
from typing import Optional, Dict, Set


class DataType(Enum):
    """Tipos de datos soportados en el lenguaje Inter_Lexer"""
    INT = "int"
    STRING = "string"
    BOOL = "bool"
    VOID = "void"
    UNKNOWN = "unknown"


class TypeCompatibility:
    """Reglas de compatibilidad de tipos para operaciones"""
    
    # Tabla de compatibilidad para operaciones binarias
    # Formato: (tipo_izq, tipo_der, operador) -> tipo_resultado
    ARITHMETIC_OPS = {'+', '-', '*', '/'}
    LOGICAL_OPS = {'&&', '||'}
    RELATIONAL_OPS = {'>', '<', '>=', '<=', '=', '<>'}
    ASSIGNMENT_OPS = {':='}
    
    # Matriz de compatibilidad de tipos para operaciones aritméticas
    @staticmethod
    def is_arithmetic_valid(left: DataType, right: DataType) -> bool:
        """Valida si una operación aritmética es válida"""
        # Solo INT + INT = INT
        if left == DataType.INT and right == DataType.INT:
            return True
        return False
    
    @staticmethod
    def is_logical_valid(left: DataType, right: DataType) -> bool:
        """Valida si una operación lógica es válida"""
        # Solo BOOL && BOOL = BOOL, BOOL || BOOL = BOOL
        if left == DataType.BOOL and right == DataType.BOOL:
            return True
        return False
    
    @staticmethod
    def is_relational_valid(left: DataType, right: DataType) -> bool:
        """Valida si una operación relacional es válida"""
        # INT > INT, INT < INT, etc = BOOL
        # STRING = STRING, STRING <> STRING
        if left == DataType.INT and right == DataType.INT:
            return True
        if left == DataType.STRING and right == DataType.STRING:
            return True
        return False
    
    @staticmethod
    def is_assignment_valid(left: DataType, right: DataType) -> bool:
        """Valida si una asignación es válida (tipos deben coincidir)"""
        if left == right:
            return True
        # Se permite asignar UNKNOWN a cualquier tipo
        if left == DataType.UNKNOWN or right == DataType.UNKNOWN:
            return True
        return False
    
    @staticmethod
    def get_operation_result_type(left: DataType, right: DataType, 
                                  operator: str) -> Optional[DataType]:
        """Retorna el tipo resultante de una operación, o None si es inválida"""
        if operator in TypeCompatibility.ARITHMETIC_OPS:
            if TypeCompatibility.is_arithmetic_valid(left, right):
                return DataType.INT
        elif operator in TypeCompatibility.LOGICAL_OPS:
            if TypeCompatibility.is_logical_valid(left, right):
                return DataType.BOOL
        elif operator in TypeCompatibility.RELATIONAL_OPS:
            if TypeCompatibility.is_relational_valid(left, right):
                return DataType.BOOL
        return None
    
    @staticmethod
    def get_unary_operation_result_type(operand: DataType, operator: str) -> Optional[DataType]:
        """Retorna el tipo resultante de una operación unaria"""
        if operator == '-':
            # Solo se puede negar números
            if operand == DataType.INT:
                return DataType.INT
        elif operator == '!':
            # Solo se puede negar booleanos
            if operand == DataType.BOOL:
                return DataType.BOOL
        return None


class TypeInference:
    """Infiere tipos basado en valores literales"""
    
    @staticmethod
    def infer_from_literal(value: str, node_type: str) -> DataType:
        """
        Infiere el tipo de un literal basado en su valor
        
        Args:
            value: El valor literal (como string)
            node_type: El tipo de nodo ('Número', 'Cadena', 'Identificador')
        
        Returns:
            El tipo de dato inferido
        """
        if node_type == "Número":
            try:
                int(value)
                return DataType.INT
            except ValueError:
                return DataType.UNKNOWN
        
        elif node_type == "Cadena":
            return DataType.STRING
        
        elif node_type == "Identificador":
            # Los identificadores pueden ser cualquier tipo
            # Su tipo real se determina al declararse
            return DataType.UNKNOWN
        
        return DataType.UNKNOWN
    
    @staticmethod
    def infer_from_operation(left_type: DataType, right_type: DataType, 
                            operator: str) -> DataType:
        """Infiere el tipo resultante de una operación"""
        result = TypeCompatibility.get_operation_result_type(left_type, right_type, operator)
        return result if result is not None else DataType.UNKNOWN
    
    @staticmethod
    def infer_from_unary_operation(operand_type: DataType, operator: str) -> DataType:
        """Infiere el tipo resultante de una operación unaria"""
        result = TypeCompatibility.get_unary_operation_result_type(operand_type, operator)
        return result if result is not None else DataType.UNKNOWN


class TypePrinter:
    """Utilidades para imprimir tipos de forma legible"""
    
    TYPE_NAMES = {
        DataType.INT: "Entero",
        DataType.STRING: "Cadena",
        DataType.BOOL: "Booleano",
        DataType.VOID: "Vacío",
        DataType.UNKNOWN: "Desconocido",
    }
    
    @staticmethod
    def format_type(dtype: DataType) -> str:
        """Retorna el nombre legible de un tipo"""
        return TypePrinter.TYPE_NAMES.get(dtype, "Desconocido")
    
    @staticmethod
    def format_type_error(left: DataType, right: DataType, operator: str) -> str:
        """Genera mensaje de error para incompatibilidad de tipos"""
        left_name = TypePrinter.format_type(left)
        right_name = TypePrinter.format_type(right)
        return f"Operación inválida: {left_name} {operator} {right_name}"
