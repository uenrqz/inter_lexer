#!/usr/bin/env python3
"""
Inter_Lexer - Compilador Léxico Inspirado en Interstellar
Migración de C++ a Python con colores temática Interstellar
"""

from src.lexer import Lexer

# Códigos ANSI de color - Temática Interstellar
CIAN = "\033[36m"      # Tokens y símbolos (espacio)
MAGENTA = "\033[35m"   # Palabras reservadas (misterio)
VERDE = "\033[32m"     # Números y valores válidos
ROJO = "\033[31m"      # Errores (peligro)
AMARILLO = "\033[33m"  # Identificadores
BLANCO = "\033[37m"    # Tabla de símbolos
RESET = "\033[0m"      # Reset
NEGRITA = "\033[1m"    # Negrita


def colored(text, color):
    """Retorna texto con color ANSI"""
    return f"{color}{text}{RESET}"


def main():
    print(colored("Ingrese código (Ctrl+D para finalizar):", CIAN))
    
    # Leer código línea por línea
    lines = []
    try:
        while True:
            line = input()
            lines.append(line)
    except EOFError:
        pass
    
    if not lines:
        print(colored("No se ingresó código.", ROJO))
        return
    
    source_code = "\n".join(lines)
    
    # Analizar
    lexer = Lexer(source_code)
    lexer.tokenize()
    
    # Paso 1: Mostrar tokens
    print(f"\n{colored('='*40, CIAN)}")
    print(colored("Paso 1: Tokens", CIAN + NEGRITA))
    print(colored('='*40, CIAN))
    
    for token in lexer.tokens:
        token_str = str(token)
        
        if "ERROR" in token_str:
            print(colored(token_str, ROJO))
        elif "Palabra reservada" in token_str:
            print(colored(token_str, MAGENTA))
        elif "Número" in token_str:
            print(colored(token_str, VERDE))
        elif "Identificador" in token_str:
            print(colored(token_str, AMARILLO))
        elif "Símbolo" in token_str or "Operador" in token_str:
            print(colored(token_str, CIAN))
        else:
            print(token_str)
    
    # Paso 2: Tabla de símbolos
    print(f"\n{colored('='*51, CIAN)}")
    print(colored("Paso 2: Tabla de Símbolos", CIAN + NEGRITA))
    print(colored('='*51, CIAN))
    print(f"{colored('ID', BLANCO):<6} {colored('Lexema', BLANCO):<20} {colored('Tipo', BLANCO):<25}")
    print(colored("-" * 51, CIAN))
    
    for token in lexer.symbol_table.get_all_tokens():
        token_id = lexer.symbol_table.tokens[token.lexeme][0]
        lexeme_short = token.lexeme[:19] if len(token.lexeme) <= 19 else token.lexeme[:16] + "..."
        
        # Colorear según tipo
        if "Palabra Reservada" in token.type.value:
            tipo_color = colored(token.type.value, MAGENTA)
        elif "Número" in token.type.value:
            tipo_color = colored(token.type.value, VERDE)
        elif "Identificador" in token.type.value:
            tipo_color = colored(token.type.value, AMARILLO)
        elif "Símbolo" in token.type.value or "Operador" in token.type.value:
            tipo_color = colored(token.type.value, CIAN)
        else:
            tipo_color = token.type.value
        
        print(f"{colored(str(token_id), BLANCO):<6} {colored(lexeme_short, BLANCO):<20} {tipo_color:<25}")
    
    # Paso 3: Código reemplazado por IDs
    print(f"\n{colored('='*40, CIAN)}")
    print(colored("Paso 3: Código Reemplazado por IDs", CIAN + NEGRITA))
    print(colored('='*40, CIAN))
    
    lexer_paso3 = Lexer(source_code)
    ids = []
    while True:
        token = lexer_paso3.next_token()
        if token.type.name == "END":
            break
        token_id = lexer.symbol_table.tokens.get(token.lexeme, (None, None))[0]
        if token_id is not None:
            ids.append(str(token_id))
    
    print(colored(" ".join(ids), VERDE))
    
    # Paso 4: Tabla de errores
    print(f"\n{colored('='*40, CIAN)}")
    print(colored("Paso 4: Tabla de Errores", CIAN + NEGRITA))
    print(colored('='*40, CIAN))
    
    if lexer.error_table.has_errors():
        for error in lexer.error_table.get_errors():
            error_str = f"{error.code.value} - {error.message}: {error.lexeme}"
            print(colored(error_str, ROJO))
    else:
        print(colored("Sin errores", VERDE))


if __name__ == "__main__":
    main()
