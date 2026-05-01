"""
lexer.py - Analizador Léxico (Lexer) para Inter_Lexer
Migrado desde C++ a Python
"""

import re
from typing import List, Optional
from .tokens import (
    Token, TokenType, RESERVED_WORDS, OPERATORS, RELATIONAL_SYMBOLS,
    SIMPLE_SYMBOLS, ALL_SYMBOLS, SymbolTable
)
from .errors import ErrorCode, ErrorTable


class Lexer:
    """Analizador léxico que tokeniza código fuente de Inter_Lexer"""
    
    # Patrones regex
    IDENTIFIER_PATTERN = re.compile(r'^[A-Za-z][A-Za-z0-9]*$')
    NUMBER_PATTERN = re.compile(r'^\d+$')
    
    def __init__(self, source_code: str):
        """
        Inicializa el lexer con código fuente
        
        Args:
            source_code: Código fuente a analizar
        """
        self.source = source_code
        self.pos = 0
        self.line = 1
        self.column = 1
        self.tokens: List[Token] = []
        self.error_table = ErrorTable()
        self.symbol_table = SymbolTable()
    
    # ==================== Métodos Utilitarios ====================
    
    def is_eof(self) -> bool:
        """Verifica si se llegó al final del archivo"""
        return self.pos >= len(self.source)
    
    def peek(self, offset: int = 0) -> str:
        """Retorna el carácter en la posición actual + offset sin avanzar"""
        pos = self.pos + offset
        if pos >= len(self.source):
            return '\0'
        return self.source[pos]
    
    def get(self) -> str:
        """Obtiene el carácter actual y avanza"""
        if self.is_eof():
            return '\0'
        
        char = self.source[self.pos]
        self.pos += 1
        
        if char == '\n':
            self.line += 1
            self.column = 1
        else:
            self.column += 1
        
        return char
    
    def skip_whitespace(self) -> None:
        """Salta espacios en blanco"""
        while not self.is_eof() and self.peek().isspace():
            self.get()

    def skip_ignored(self) -> None:
        """Salta espacios y comentarios de línea."""
        while True:
            self.skip_whitespace()

            if self.is_eof() or self.peek() != '#':
                break

            while not self.is_eof() and self.peek() != '\n':
                self.get()
    
    # ==================== Lectura de Tokens ====================
    
    def read_identifier_or_reserved(self) -> Token:
        """Lee un identificador o palabra reservada"""
        start_line = self.line
        start_column = self.column
        start_pos = self.pos
        
        # Leer primero carácter (debe ser letra)
        char = self.peek()
        if not char.isalpha():
            self.get()
            return Token(
                TokenType.ERROR,
                char,
                start_line,
                start_column,
                error_code=ErrorCode.INVALID_IDENTIFIER,
                note="Identificador inválido"
            )
        
        # Leer resto del identificador
        while not self.is_eof() and (self.peek().isalnum() or self.peek() == '_'):
            self.get()
        
        lexeme = self.source[start_pos:self.pos]
        
        # Validar longitud
        if len(lexeme) > 10:
            return Token(
                TokenType.ERROR,
                lexeme,
                start_line,
                start_column,
                error_code=ErrorCode.IDENTIFIER_TOO_LONG,
                note="Identificador demasiado largo (max 10)"
            )
        
        # Verificar si es palabra reservada (case-sensitive)
        if lexeme in RESERVED_WORDS:
            return Token(
                TokenType.RESERVED_WORD,
                lexeme,
                start_line,
                start_column,
                note=RESERVED_WORDS[lexeme]
            )
        
        # Es identificador válido
        return Token(
            TokenType.IDENTIFIER,
            lexeme,
            start_line,
            start_column
        )
    
    def read_number(self) -> Token:
        """Lee un número entero"""
        start_line = self.line
        start_column = self.column
        start_pos = self.pos
        
        # Leer todos los dígitos
        while not self.is_eof() and self.peek().isdigit():
            self.get()
        
        lexeme = self.source[start_pos:self.pos]
        
        # Validar patrón
        if not self.NUMBER_PATTERN.match(lexeme):
            return Token(
                TokenType.ERROR,
                lexeme,
                start_line,
                start_column,
                error_code=ErrorCode.INVALID_NUMBER,
                note="Número inválido"
            )
        
        # Convertir a int y validar rango
        try:
            value = int(lexeme)
            if value < 0 or value > 100:
                return Token(
                    TokenType.ERROR,
                    lexeme,
                    start_line,
                    start_column,
                    error_code=ErrorCode.NUMBER_OUT_OF_RANGE,
                    note="Número fuera de rango [0,100]"
                )
            
            return Token(
                TokenType.NUMBER,
                lexeme,
                start_line,
                start_column,
                number_value=value
            )
        except ValueError:
            return Token(
                TokenType.ERROR,
                lexeme,
                start_line,
                start_column,
                error_code=ErrorCode.INVALID_NUMBER,
                note="Número inválido"
            )
    
    def read_string(self) -> Token:
        """Lee una cadena de caracteres entre comillas dobles"""
        start_line = self.line
        start_column = self.column
        
        # Consumir comilla de apertura
        self.get()  # '"'
        
        content_start = self.pos
        has_letters = False
        has_digits = False
        has_special = False
        contains_asdfg = False
        
        # Leer contenido hasta comilla de cierre
        while not self.is_eof() and self.peek() != '"':
            char = self.peek()
            
            if char.isalpha():
                has_letters = True
            elif char.isdigit():
                has_digits = True
            else:
                has_special = True
            
            self.get()
        
        content = self.source[content_start:self.pos]
        
        # Verificar si contiene "asdfg"
        if "asdfg" in content:
            contains_asdfg = True
        
        # Verificar cierre
        if self.is_eof() or self.peek() != '"':
            return Token(
                TokenType.ERROR,
                content,
                start_line,
                start_column,
                error_code=ErrorCode.UNTERMINATED_STRING,
                note="Cadena sin cierre"
            )
        
        # Consumir comilla de cierre
        self.get()  # '"'
        
        # Clasificar cadena
        note = "Cadena"
        if not has_special:
            if has_letters and not has_digits:
                note = "Cadena (solo letras)"
            elif has_letters and has_digits:
                note = "Cadena (letras y números)"
        
        if contains_asdfg:
            note += " [contiene asdfg]"
        
        return Token(
            TokenType.STRING,
            content,
            start_line,
            start_column,
            note=note
        )
    
    def read_operator_or_symbol(self) -> Token:
        """Lee operador o símbolo"""
        start_line = self.line
        start_column = self.column
        
        # Intentar operador/símbolo de 2 caracteres (maximal munch)
        if not self.is_eof():
            two_char = self.peek() + self.peek(1)
            
            # Verificar operadores de 2 caracteres
            if two_char in OPERATORS:
                self.get()
                self.get()
                return Token(
                    TokenType.OPERATOR,
                    two_char,
                    start_line,
                    start_column
                )
            
            # Verificar símbolos relacionales de 2 caracteres
            if two_char in RELATIONAL_SYMBOLS:
                self.get()
                self.get()
                return Token(
                    TokenType.SYMBOL,
                    two_char,
                    start_line,
                    start_column
                )
        
        # Leer un carácter
        char = self.get()
        
        # Operadores de 1 carácter
        if char in OPERATORS:
            return Token(
                TokenType.OPERATOR,
                char,
                start_line,
                start_column
            )
        
        # Símbolos de 1 carácter
        if char in ALL_SYMBOLS:
            return Token(
                TokenType.SYMBOL,
                char,
                start_line,
                start_column
            )
        
        # Símbolo desconocido
        return Token(
            TokenType.ERROR,
            char,
            start_line,
            start_column,
            error_code=ErrorCode.UNKNOWN_SYMBOL,
            note="Símbolo desconocido"
        )
    
    # ==================== Tokenización Principal ====================
    
    def next_token(self) -> Token:
        """Retorna el siguiente token"""
        self.skip_ignored()
        
        if self.is_eof():
            return Token(TokenType.END, "", self.line, self.column)
        
        char = self.peek()
        
        # Identificadores o palabras reservadas
        if char.isalpha() or char == '_':
            return self.read_identifier_or_reserved()
        
        # Números
        if char.isdigit():
            return self.read_number()
        
        # Cadenas
        if char == '"':
            return self.read_string()
        
        # Operadores y símbolos
        return self.read_operator_or_symbol()
    
    def tokenize(self) -> List[Token]:
        """Tokeniza todo el código fuente y retorna lista de tokens"""
        self.tokens = []
        self.symbol_table.clear()
        self.error_table.clear()
        
        while True:
            token = self.next_token()
            
            if token.type == TokenType.END:
                break
            
            # Agregar a tabla de símbolos si no es error
            if token.type != TokenType.ERROR:
                token_id = self.symbol_table.add_token(token)
            
            # Registrar errores
            if token.type == TokenType.ERROR:
                self.error_table.add_error(
                    token.error_code,
                    token.lexeme,
                    token.line,
                    token.column
                )
            
            self.tokens.append(token)
        
        return self.tokens
    
    # ==================== Métodos de Salida ====================
    
    def print_tokens(self) -> None:
        """Imprime todos los tokens encontrados"""
        print("\n========== TOKENS ==========")
        for token in self.tokens:
            print(token)
    
    def print_symbol_table(self) -> None:
        """Imprime tabla de símbolos"""
        print("\n========== TABLA DE SÍMBOLOS ==========")
        print(f"{'ID':<6} {'LEXEMA':<20} {'TIPO':<25} {'NOTA':<20}")
        print("-" * 71)
        
        for token in self.symbol_table.get_all_tokens():
            lexeme_display = token.lexeme[:19] if len(token.lexeme) <= 19 else token.lexeme[:16] + "..."
            note_display = token.note[:19] if len(token.note) <= 19 else token.note[:16] + "..."
            
            print(f"{self.symbol_table.tokens[token.lexeme][0]:<6} {lexeme_display:<20} {token.type.value:<25} {note_display:<20}")
    
    def print_error_table(self) -> None:
        """Imprime tabla de errores"""
        if self.error_table.has_errors():
            print("\n========== TABLA DE ERRORES ==========")
            self.error_table.print_errors()
        else:
            print("\n========== TABLA DE ERRORES ==========")
            print("(Sin errores)")
    
    def print_full_report(self) -> None:
        """Imprime reporte completo"""
        self.print_tokens()
        self.print_symbol_table()
        self.print_error_table()
