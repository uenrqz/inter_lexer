"""
semantic_errors.py - Códigos de error semántico y manejo de errores
Parte del compilador Inter_Lexer - Análisis Semántico
"""

from enum import Enum
from dataclasses import dataclass
from typing import List


class SemanticErrorCode(Enum):
    """Códigos de error semántico"""
    NONE = "Sem000"
    UNDEFINED_VARIABLE = "Sem001"
    DUPLICATE_DECLARATION = "Sem002"
    RESERVED_WORD_USED = "Sem003"
    UNINITIALIZED_VARIABLE = "Sem004"
    IMMUTABLE_MODIFICATION = "Sem005"
    UNDEFINED_FUNCTION = "Sem006"
    INCORRECT_ARGUMENTS = "Sem007"
    TYPE_MISMATCH = "Sem008"


SEMANTIC_ERROR_MESSAGES = {
    SemanticErrorCode.UNDEFINED_VARIABLE: "Variable no declarada",
    SemanticErrorCode.DUPLICATE_DECLARATION: "Variable ya declarada en este scope",
    SemanticErrorCode.RESERVED_WORD_USED: "No se puede usar palabra reservada como variable",
    SemanticErrorCode.UNINITIALIZED_VARIABLE: "Variable usada sin inicializar",
    SemanticErrorCode.IMMUTABLE_MODIFICATION: "Intento de modificación de constante",
    SemanticErrorCode.UNDEFINED_FUNCTION: "Función no declarada",
    SemanticErrorCode.INCORRECT_ARGUMENTS: "Número o tipo de argumentos incorrecto",
    SemanticErrorCode.TYPE_MISMATCH: "Incompatibilidad de tipos",
}


@dataclass
class SemanticError:
    """Representa un error encontrado durante el análisis semántico"""
    code: SemanticErrorCode
    name: str  # Nombre de variable/función/símbolo
    line: int
    column: int
    context: str = ""  # Contexto adicional del error
    
    @property
    def message(self) -> str:
        """Retorna el mensaje de error"""
        return SEMANTIC_ERROR_MESSAGES.get(self.code, "Error semántico desconocido")
    
    def __str__(self) -> str:
        """Representación en string del error"""
        msg = f"{self.code.value} - {self.message}: {self.name}"
        if self.context:
            msg += f" ({self.context})"
        return msg
    
    def __repr__(self) -> str:
        """Representación para debugging"""
        return f"SemanticError({self.code.name}, '{self.name}', {self.line}:{self.column})"


class SemanticErrorTable:
    """Tabla de errores semánticos encontrados durante el análisis"""
    
    def __init__(self):
        self.errors: List[SemanticError] = []
    
    def add_error(self, code: SemanticErrorCode, name: str, line: int, 
                  column: int, context: str = "") -> None:
        """Agrega un error semántico a la tabla"""
        error = SemanticError(code, name, line, column, context)
        self.errors.append(error)
    
    def add_undefined_variable(self, name: str, line: int, column: int) -> None:
        """Agrega error de variable no definida"""
        self.add_error(SemanticErrorCode.UNDEFINED_VARIABLE, name, line, column)
    
    def add_duplicate_declaration(self, name: str, line: int, column: int) -> None:
        """Agrega error de declaración duplicada"""
        self.add_error(SemanticErrorCode.DUPLICATE_DECLARATION, name, line, column)
    
    def add_reserved_word_error(self, name: str, line: int, column: int) -> None:
        """Agrega error de palabra reservada usada como variable"""
        self.add_error(SemanticErrorCode.RESERVED_WORD_USED, name, line, column)
    
    def add_uninitialized_variable(self, name: str, line: int, column: int) -> None:
        """Agrega error de variable usada sin inicializar"""
        self.add_error(SemanticErrorCode.UNINITIALIZED_VARIABLE, name, line, column)
    
    def add_type_mismatch(self, name: str, line: int, column: int, 
                         context: str = "") -> None:
        """Agrega error de incompatibilidad de tipos"""
        self.add_error(SemanticErrorCode.TYPE_MISMATCH, name, line, column, context)
    
    def add_undefined_function(self, name: str, line: int, column: int) -> None:
        """Agrega error de función no definida"""
        self.add_error(SemanticErrorCode.UNDEFINED_FUNCTION, name, line, column)
    
    def add_incorrect_arguments(self, name: str, line: int, column: int, 
                               context: str = "") -> None:
        """Agrega error de argumentos incorrectos"""
        self.add_error(SemanticErrorCode.INCORRECT_ARGUMENTS, name, line, column, context)
    
    def has_errors(self) -> bool:
        """Verifica si hay errores"""
        return len(self.errors) > 0
    
    def get_errors(self) -> List[SemanticError]:
        """Retorna lista de errores"""
        return self.errors
    
    def get_error_count(self) -> int:
        """Retorna cantidad de errores"""
        return len(self.errors)
    
    def clear(self) -> None:
        """Limpia la tabla de errores"""
        self.errors.clear()
    
    def print_errors(self) -> None:
        """Imprime tabla de errores formateada"""
        if not self.has_errors():
            return
        
        print("\n--- ERRORES SEMÁNTICOS ---")
        for i, error in enumerate(self.errors, 1):
            print(f"{i}. {error}")
