"""
tokens.py - Definiciones de tipos de token y clase Token
Parte del compilador Inter_Lexer
"""

from enum import Enum
from dataclasses import dataclass
from typing import Optional
from .errors import ErrorCode


class TokenType(Enum):
    """Enumeración de tipos de token"""
    IDENTIFIER = "Identificador"
    RESERVED_WORD = "Palabra Reservada"
    NUMBER = "Número"
    STRING = "Cadena"
    OPERATOR = "Operador"
    SYMBOL = "Símbolo"
    ERROR = "Error"
    END = "Fin"


@dataclass
class Token:
    """Estructura para representar un token"""
    type: TokenType
    lexeme: str
    line: int
    column: int
    number_value: Optional[int] = None
    note: str = ""
    error_code: ErrorCode = ErrorCode.NONE
    
    def __repr__(self) -> str:
        """Representación legible del token"""
        if self.type == TokenType.ERROR:
            return f"ERROR [{self.error_code.value}] - {self.note}: {self.lexeme}"
        
        if self.type == TokenType.NUMBER:
            return f"Número entero {self.number_value}"
        
        if self.type == TokenType.RESERVED_WORD:
            return f"Palabra reservada {self.lexeme}"
        
        if self.type == TokenType.IDENTIFIER:
            return f"Identificador {self.lexeme}"
        
        if self.type == TokenType.STRING:
            if self.note:
                return f'{self.note}: "{self.lexeme}"'
            return f'Cadena: "{self.lexeme}"'
        
        if self.type == TokenType.OPERATOR:
            return f"Operador {self.lexeme}"
        
        if self.type == TokenType.SYMBOL:
            return f"Símbolo {self.lexeme}"
        
        return f"{self.type.value} {self.lexeme}"


# Palabras reservadas de Inter_Lexer (18 palabras tema Interstellar)
# Nota: Todas deben tener 10 caracteres o menos para cumplir con validaciones
RESERVED_WORDS = {
    # Condicionales (2)
    "PUERTA": "if",
    "CAMINO": "else",
    
    # Ciclos (2)
    "ORBITA": "while",
    "RUTA": "for",  # Cambié TRAYECTORIA (11 chars) por RUTA (4 chars)
    
    # Funciones y bloques (3)
    "MISION": "function",
    "VOLVER": "return",
    "AGUJERO": "end",
    
    # Variables y operaciones (3)
    "NAVE": "var",
    "TRANSMITIR": "print",
    "SEÑAL": "input",
    
    # Tipos de datos (3) - NUEVOS
    "TIEMPO": "int",         # Enteros (el tiempo como 5ta dimensión)
    "VERDAD": "boolean",     # Booleanos (realidad vs ficción)
    "MENSAJE": "string",     # Cadenas (transmisiones)
    
    # Estructuras de datos (2)
    "DIMENSION": "class",
    "ESTACION": "module",
    
    # Control de flujo (3)
    "HORIZONTE": "break",
    "CUANTICO": "switch",
    "INFINITO": "while_true",  # Cambié TIEMPORELATIVO (14 chars) por INFINITO (8 chars)
}


# Operadores (1 o 2 caracteres)
OPERATORS = {
    "+": "suma",
    "-": "resta",
    "*": "multiplicación",
    "/": "división",
    ":=": "asignación",
}


# Símbolos relacionales (1 o 2 caracteres)
RELATIONAL_SYMBOLS = {
    ">=": "mayor o igual",
    "<=": "menor o igual",
    "<>": "diferente",
    "..": "rango",
    ">": "mayor que",
    "<": "menor que",
    "=": "igual",
}


# Símbolos simples
SIMPLE_SYMBOLS = {
    "{": "bloque abierto",
    "}": "bloque cerrado",
    "[": "arreglo abierto",
    "]": "arreglo cerrado",
    "(": "paréntesis abierto",
    ")": "paréntesis cerrado",
    ",": "separador",
    ";": "fin de sentencia",
}


# Todos los símbolos combinados
ALL_SYMBOLS = {**RELATIONAL_SYMBOLS, **SIMPLE_SYMBOLS}


class SymbolTable:
    """Tabla de símbolos que almacena tokens únicos"""
    def __init__(self):
        self.tokens: dict[str, tuple[int, Token]] = {}  # lexeme -> (id, token)
        self.current_id = 0
    
    def add_token(self, token: Token) -> int:
        """Agrega un token a la tabla y retorna su ID"""
        if token.lexeme not in self.tokens:
            token_id = self.current_id
            self.tokens[token.lexeme] = (token_id, token)
            self.current_id += 2  # IDs pares
            return token_id
        return self.tokens[token.lexeme][0]
    
    def get_all_tokens(self) -> list[Token]:
        """Retorna lista de tokens únicos ordenados por ID"""
        return [token for _, token in sorted(self.tokens.values(), key=lambda x: x[0])]
    
    def get_token_by_id(self, token_id: int) -> Optional[Token]:
        """Busca un token por su ID"""
        for _, (tid, token) in self.tokens.items():
            if tid == token_id:
                return token
        return None
    
    def clear(self):
        """Limpia la tabla de símbolos"""
        self.tokens.clear()
        self.current_id = 0
