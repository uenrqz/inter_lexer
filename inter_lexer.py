#!/usr/bin/env python3
"""
Inter_Lexer - Compilador Léxico Inspirado en Interstellar
Migración de C++ a Python con colores temática Interstellar

Estructura de un compilador real:
1. Análisis Léxico
2. Análisis Sintáctico
3. Análisis Semántico
"""

from src.lexer import Lexer
from src.parser import Parser
from src.derivation_tree import DerivationTree, GrammarVisualizer
from src.semantic_analyzer import SemanticAnalyzer
from src.interpreter import Interpreter, ExecutionError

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
    
    # FASE 1: ANÁLISIS LÉXICO
    print(f"\n{colored('='*60, CIAN)}")
    print(colored("FASE 1: ANÁLISIS LÉXICO", CIAN + NEGRITA))
    print(colored('='*60, CIAN))
    
    lexer = Lexer(source_code)
    lexer.tokenize()
    
    # Paso 1: Mostrar tokens
    print(f"\n{colored('Paso 1: Tokens', CIAN + NEGRITA)}")
    print(colored('─' * 60, CIAN))
    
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
    print(f"\n{colored('Paso 2: Tabla de Símbolos', CIAN + NEGRITA)}")
    print(colored('─' * 60, CIAN))
    print(f"{colored('ID', BLANCO):<6} {colored('Lexema', BLANCO):<20} {colored('Tipo', BLANCO):<34}")
    print(colored("-" * 60, CIAN))
    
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
        
        print(f"{colored(str(token_id), BLANCO):<6} {colored(lexeme_short, BLANCO):<20} {tipo_color:<34}")
    
    # Paso 3: Código reemplazado por IDs
    print(f"\n{colored('Paso 3: Código Reemplazado por IDs', CIAN + NEGRITA)}")
    print(colored('─' * 60, CIAN))
    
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
    
    # FASE 2: ANÁLISIS SINTÁCTICO
    print(f"\n{colored('='*60, CIAN)}")
    print(colored("FASE 2: ANÁLISIS SINTÁCTICO", CIAN + NEGRITA))
    print(colored('='*60, CIAN))
    
    # Parser
    tokens_for_parser = [t for t in lexer.tokens if not hasattr(t, 'error_code') or t.type.name != "ERROR"]
    if not tokens_for_parser:
        tokens_for_parser = lexer.tokens
    
    parser = Parser(tokens_for_parser)
    ast = parser.parse()
    
    # Gramática BNF
    print(f"\n{colored('Gramática BNF/EBNF de Inter_Lexer', CIAN + NEGRITA)}")
    print(colored('─' * 60, CIAN))
    
    grammar_viz = GrammarVisualizer()
    colors = {
        'RESET': RESET,
        'CYAN': CIAN,
        'MAGENTA': MAGENTA,
        'GREEN': VERDE,
        'YELLOW': AMARILLO
    }
    print(grammar_viz.print_bnf_rules(colors))
    
    # Árbol de derivación (si no hay errores sintácticos)
    if not parser.errors and ast and ast.children:
        print(f"\n{colored('Árbol de Derivación (AST)', CIAN + NEGRITA)}")
        print(colored('─' * 60, CIAN))
        tree = DerivationTree(ast)
        print(tree.print_tree(colors))
        
        stats = tree.get_statistics()
        print(f"\n{colored('Estadísticas del Árbol:', CIAN + NEGRITA)}")
        print(f"  Nodos totales: {colored(str(stats['total_nodes']), VERDE)}")
        print(f"  Nodos hoja: {colored(str(stats['leaf_nodes']), VERDE)}")
        print(f"  Profundidad máxima: {colored(str(stats['max_depth']), VERDE)}")
        print(f"  Tipos de nodos: {colored(str(len(stats['node_types'])), VERDE)}")
    
    # FASE 3: ANÁLISIS SEMÁNTICO
    print(f"\n{colored('='*60, CIAN)}")
    print(colored("FASE 3: ANÁLISIS SEMÁNTICO", CIAN + NEGRITA))
    print(colored('='*60, CIAN))
    
    semantic_analyzer = SemanticAnalyzer()
    semantic_error_table = semantic_analyzer.analyze(ast) if ast and ast.children else None
    
    if semantic_error_table and semantic_error_table.has_errors():
        print(f"\n{colored('Tabla de Símbolos:', CIAN + NEGRITA)}")
        print(colored('─' * 60, CIAN))
        semantic_analyzer.symbol_table.print_table()
        
        print(f"\n{colored('Validaciones Semánticas:', CIAN + NEGRITA)}")
        print(colored('─' * 60, CIAN))
        print(colored(f"Total de símbolos: {colored(str(len(semantic_analyzer.symbol_table.get_all_symbols())), VERDE)}", CIAN))
        print(colored(f"Errores encontrados: {colored(str(semantic_error_table.get_error_count()), ROJO)}", CIAN))
    elif semantic_error_table:
        print(f"\n{colored('Tabla de Símbolos:', CIAN + NEGRITA)}")
        print(colored('─' * 60, CIAN))
        semantic_analyzer.symbol_table.print_table()
        
        print(f"\n{colored('Validaciones Semánticas:', CIAN + NEGRITA)}")
        print(colored('─' * 60, CIAN))
        print(colored("✓ Todas las validaciones completadas sin errores", VERDE))
        print(colored(f"Total de símbolos: {colored(str(len(semantic_analyzer.symbol_table.get_all_symbols())), VERDE)}", CIAN))
    else:
        print(colored("(AST vacío o error en análisis sintáctico)", AMARILLO))

    # FASE 4: EJECUCIÓN
    can_execute = (
        not lexer.error_table.has_errors()
        and not parser.errors
        and semantic_error_table is not None
        and not semantic_error_table.has_errors()
        and ast is not None
        and bool(ast.children)
    )

    if can_execute:
        print(f"\n{colored('='*60, CIAN)}")
        print(colored("FASE 4: EJECUCIÓN", CIAN + NEGRITA))
        print(colored('='*60, CIAN))

        try:
            interpreter = Interpreter()
            outputs = interpreter.execute(ast)

            print(f"\n{colored('Salida del programa:', CIAN + NEGRITA)}")
            print(colored('─' * 60, CIAN))

            if outputs:
                for value in outputs:
                    print(colored(value, VERDE))
            else:
                print(colored('(El programa no generó salida)', AMARILLO))
        except ExecutionError as execution_error:
            print(colored(f"Error en ejecución: {execution_error}", ROJO + NEGRITA))
    
    # PASO 5: TABLA UNIFICADA DE ERRORES DEL COMPILADOR
    print(f"\n{colored('='*60, CIAN)}")
    print(colored("PASO 5: TABLA DE ERRORES DEL COMPILADOR", CIAN + NEGRITA))
    print(colored('='*60, CIAN))
    
    has_errors = False
    
    # ERRORES LÉXICOS
    if lexer.error_table.has_errors():
        has_errors = True
        print(f"\n{colored('📌 ERRORES LÉXICOS (Análisis Léxico)', ROJO + NEGRITA)}")
        print(colored('─' * 60, ROJO))
        print(f"{colored('CÓDIGO', BLANCO):<10} {colored('MENSAJE', BLANCO):<35} {colored('LEXEMA', BLANCO):<15}")
        print(colored('─' * 60, ROJO))
        
        for error in lexer.error_table.get_errors():
            msg_short = error.message[:32] if len(error.message) <= 32 else error.message[:29] + "..."
            print(colored(f"{error.code.value:<10} {msg_short:<35} {error.lexeme:<15}", ROJO))
    
    # ERRORES SINTÁCTICOS
    if parser.errors:
        has_errors = True
        print(f"\n{colored('📌 ERRORES SINTÁCTICOS (Análisis Sintáctico)', ROJO + NEGRITA)}")
        print(colored('─' * 60, ROJO))
        print(f"{colored('CÓDIGO', BLANCO):<10} {colored('TIPO', BLANCO):<20} {colored('DESCRIPCIÓN', BLANCO):<30}")
        print(colored('─' * 60, ROJO))
        
        for i, error in enumerate(parser.errors, 1):
            error_type = "Token inesperado"
            if "Se esperaba" in error.message:
                error_type = "Token faltante"
            elif "Fin inesperado" in error.message:
                error_type = "Fin prematuro"
            
            desc_short = error.message[:27] if len(error.message) <= 27 else error.message[:24] + "..."
            print(colored(f"S{i:03d}       {error_type:<20} {desc_short:<30}", ROJO))
    
    # ERRORES SEMÁNTICOS
    semantic_errors_list = []
    if semantic_error_table and semantic_error_table.has_errors():
        semantic_errors_list = semantic_error_table.get_errors()
        has_errors = True
        print(f"\n{colored('📌 ERRORES SEMÁNTICOS (Análisis Semántico)', ROJO + NEGRITA)}")
        print(colored('─' * 60, ROJO))
        print(f"{colored('CÓDIGO', BLANCO):<10} {colored('SÍMBOLO', BLANCO):<20} {colored('DESCRIPCIÓN', BLANCO):<30}")
        print(colored('─' * 60, ROJO))
        
        for error in semantic_errors_list:
            desc_short = error.message[:27] if len(error.message) <= 27 else error.message[:24] + "..."
            print(colored(f"{error.code.value:<10} {error.name:<20} {desc_short:<30}", ROJO))
    
    # RESUMEN FINAL
    print(f"\n{colored('='*60, CIAN)}")
    if not has_errors and not parser.errors:
        print(colored("✓ COMPILACIÓN EXITOSA - Sin errores", VERDE + NEGRITA))
    else:
        total_errors = (len(lexer.error_table.get_errors() if lexer.error_table.has_errors() else []) + 
                       len(parser.errors) + 
                       len(semantic_errors_list))
        print(colored(f"✗ COMPILACIÓN FALLIDA - {total_errors} error(es) encontrado(s)", ROJO + NEGRITA))
    print(colored('='*60, CIAN))


if __name__ == "__main__":
    main()
