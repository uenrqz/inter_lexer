"""
errors.py - Definiciones de códigos de error y manejo de errores
Parte del compilador Inter_Lexer
"""

from enum import Enum
from dataclasses import dataclass
from typing import List


class ErrorCode(Enum):
    """Códigos de error del lexer"""
    NONE = "E000"
    IDENTIFIER_TOO_LONG = "E001"
    INVALID_IDENTIFIER = "E002"
    NUMBER_OUT_OF_RANGE = "E003"
    UNTERMINATED_STRING = "E004"
    UNKNOWN_SYMBOL = "E005"
    INVALID_NUMBER = "E006"


ERROR_MESSAGES = {
    ErrorCode.IDENTIFIER_TOO_LONG: "Identificador demasiado largo (max 10)",
    ErrorCode.INVALID_IDENTIFIER: "Identificador inválido",
    ErrorCode.NUMBER_OUT_OF_RANGE: "Número fuera de rango [0,100]",
    ErrorCode.UNTERMINATED_STRING: "Cadena sin cierre",
    ErrorCode.UNKNOWN_SYMBOL: "Símbolo desconocido",
    ErrorCode.INVALID_NUMBER: "Número inválido",
}


@dataclass
class LexerError:
    """Representa un error encontrado durante el análisis léxico"""
    code: ErrorCode
    lexeme: str
    line: int
    column: int
    
    @property
    def message(self) -> str:
        """Retorna el mensaje de error"""
        return ERROR_MESSAGES.get(self.code, "Error desconocido")
    
    def __str__(self) -> str:
        """Representación en string del error"""
        return f"{self.code.value} - {self.message}: {self.lexeme}"
    
    def __repr__(self) -> str:
        """Representación para debugging"""
        return f"LexerError({self.code.name}, '{self.lexeme}', {self.line}:{self.column})"


class ErrorTable:
    """Tabla de errores encontrados durante el análisis"""
    def __init__(self):
        self.errors: List[LexerError] = []
    
    def add_error(self, code: ErrorCode, lexeme: str, line: int, column: int) -> None:
        """Agrega un error a la tabla"""
        error = LexerError(code, lexeme, line, column)
        self.errors.append(error)
    
    def has_errors(self) -> bool:
        """Verifica si hay errores"""
        return len(self.errors) > 0
    
    def get_errors(self) -> List[LexerError]:
        """Retorna lista de errores"""
        return self.errors
    
    def print_errors(self) -> None:
        """Imprime tabla de errores formateada"""
        if not self.has_errors():
            return
        
        print("\n--- TABLA DE ERRORES ---")
        for error in self.errors:
            print(f"{error}")
    
    def clear(self) -> None:
        """Limpia la tabla de errores"""
        self.errors.clear()
    
    def __str__(self) -> str:
        """Representación en string"""
        if not self.has_errors():
            return "(Sin errores)"
        return "\n".join(str(e) for e in self.errors)
