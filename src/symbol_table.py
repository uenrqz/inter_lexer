"""
symbol_table.py - Tabla de símbolos con gestión de scopes
Parte del compilador Inter_Lexer - Análisis Semántico
"""

from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass
from enum import Enum
from src.semantic_types import DataType


class SymbolKind(Enum):
    """Tipos de símbolos en la tabla"""
    VARIABLE = "variable"
    FUNCTION = "función"
    PARAMETER = "parámetro"
    CONSTANT = "constante"


@dataclass
class Symbol:
    """Representa un símbolo en la tabla de símbolos"""
    name: str
    dtype: DataType
    kind: SymbolKind
    line: int
    column: int
    is_initialized: bool = False
    scope_level: int = 0
    
    def __repr__(self) -> str:
        return f"Symbol({self.name}, {self.dtype.value}, {self.kind.value}, initialized={self.is_initialized})"


class SymbolTable:
    """
    Tabla de símbolos con gestión de scopes múltiples.
    Mantiene un stack de tablas, una por scope.
    """
    
    def __init__(self):
        # Stack de tablas de símbolos (una por scope)
        self.scope_stack: List[Dict[str, Symbol]] = []
        self.scope_stack.append({})  # Scope global
        self.scope_level = 0
    
    def push_scope(self) -> None:
        """Abre un nuevo scope"""
        self.scope_stack.append({})
        self.scope_level += 1
    
    def pop_scope(self) -> None:
        """Cierra el scope actual"""
        if self.scope_level > 0:
            self.scope_stack.pop()
            self.scope_level -= 1
    
    def declare(self, name: str, dtype: DataType, kind: SymbolKind,
                line: int, column: int, is_initialized: bool = False) -> bool:
        """
        Declara un símbolo en el scope actual
        Retorna True si es exitoso, False si ya existe
        """
        current_scope = self.scope_stack[-1]
        
        if name in current_scope:
            return False  # Ya existe en este scope
        
        symbol = Symbol(
            name=name,
            dtype=dtype,
            kind=kind,
            line=line,
            column=column,
            is_initialized=is_initialized,
            scope_level=self.scope_level
        )
        
        current_scope[name] = symbol
        return True
    
    def lookup(self, name: str) -> Optional[Symbol]:
        """
        Busca un símbolo empezando del scope actual hacia el global
        Retorna el símbolo si lo encuentra, None si no existe
        """
        # Buscar de scope actual hacia atrás (más reciente a más antiguo)
        for scope in reversed(self.scope_stack):
            if name in scope:
                return scope[name]
        return None
    
    def lookup_in_current_scope(self, name: str) -> Optional[Symbol]:
        """Busca un símbolo solo en el scope actual"""
        return self.scope_stack[-1].get(name)
    
    def exists(self, name: str) -> bool:
        """Verifica si un símbolo existe en algún scope"""
        return self.lookup(name) is not None
    
    def mark_initialized(self, name: str) -> bool:
        """Marca un símbolo como inicializado"""
        symbol = self.lookup(name)
        if symbol:
            symbol.is_initialized = True
            return True
        return False
    
    def is_initialized(self, name: str) -> bool:
        """Verifica si un símbolo está inicializado"""
        symbol = self.lookup(name)
        return symbol.is_initialized if symbol else False
    
    def get_symbol_info(self, name: str) -> Optional[Dict]:
        """Retorna información completa de un símbolo"""
        symbol = self.lookup(name)
        if not symbol:
            return None
        
        return {
            'name': symbol.name,
            'type': symbol.dtype.value,
            'kind': symbol.kind.value,
            'line': symbol.line,
            'column': symbol.column,
            'initialized': symbol.is_initialized,
            'scope_level': symbol.scope_level,
        }
    
    def get_current_scope_symbols(self) -> Dict[str, Symbol]:
        """Retorna todos los símbolos del scope actual"""
        return self.scope_stack[-1].copy()
    
    def get_all_symbols(self) -> List[Symbol]:
        """Retorna todos los símbolos de todos los scopes"""
        all_symbols = []
        for scope in self.scope_stack:
            all_symbols.extend(scope.values())
        return all_symbols
    
    def print_table(self) -> None:
        """Imprime la tabla de símbolos actual formateada"""
        print("\n" + "="*70)
        print("TABLA DE SÍMBOLOS")
        print("="*70)
        
        if self.scope_level == 0:
            print("Scope Global")
        else:
            print(f"Scope Nivel {self.scope_level}")
        
        print("-"*70)
        
        current_scope = self.scope_stack[-1]
        
        if not current_scope:
            print("(vacío)")
            return
        
        # Encabezado
        print(f"{'Nombre':<20} {'Tipo':<15} {'Clase':<12} {'Init':<6} {'Línea':<5}")
        print("-"*70)
        
        for symbol in current_scope.values():
            init_str = "✓" if symbol.is_initialized else "✗"
            print(f"{symbol.name:<20} {symbol.dtype.value:<15} {symbol.kind.value:<12} {init_str:<6} {symbol.line:<5}")
        
        print("="*70)
    
    def print_all_scopes(self) -> None:
        """Imprime tabla de símbolos de todos los scopes"""
        print("\n" + "="*70)
        print("TABLA DE SÍMBOLOS - TODOS LOS SCOPES")
        print("="*70)
        
        for level, scope in enumerate(self.scope_stack):
            if level == 0:
                print(f"\nScope Global:")
            else:
                print(f"\nScope Nivel {level}:")
            
            print("-"*70)
            
            if not scope:
                print("(vacío)")
                continue
            
            print(f"{'Nombre':<20} {'Tipo':<15} {'Clase':<12} {'Init':<6}")
            print("-"*70)
            
            for symbol in scope.values():
                init_str = "✓" if symbol.is_initialized else "✗"
                print(f"{symbol.name:<20} {symbol.dtype.value:<15} {symbol.kind.value:<12} {init_str:<6}")
        
        print("="*70)
    
    def clear(self) -> None:
        """Limpia la tabla de símbolos"""
        self.scope_stack = [{}]
        self.scope_level = 0
