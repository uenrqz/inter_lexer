"""
grammar.py - Definición BNF/EBNF de Inter_Lexer
Gramática completa para el compilador
"""

# GRAMÁTICA BNF/EBNF COMPLETA DE ASTROLANG
GRAMMAR_BNF = """
# PROGRAMA
<programa> ::= <bloque> | <programa> <bloque>

# BLOQUES
<bloque> ::= <declaracion> | <sentencia> | <funcion>

# DECLARACIONES
<declaracion> ::= NAVE <identificador> ":=" <expresion> ";"

# FUNCIONES
<funcion> ::= MISION <identificador> "(" <parametros> ")" "{" <bloque> "}"
            | MISION <identificador> "(" ")" "{" <bloque> "}"

<parametros> ::= <identificador> | <parametros> "," <identificador>

# SENTENCIAS
<sentencia> ::= <asignacion> | <condicional> | <bucle> | <entrada_salida> | <return>

# ASIGNACIÓN
<asignacion> ::= <identificador> ":=" <expresion> ";"

# CONDICIONAL
<condicional> ::= PUERTA "(" <expresion> ")" "{" <bloque> "}"
                | PUERTA "(" <expresion> ")" "{" <bloque> "}" CAMINO "{" <bloque> "}"

# BUCLES
<bucle> ::= ORBITA "(" <expresion> ")" "{" <bloque> "}"
          | RUTA "(" <asignacion> ";" <expresion> ";" <asignacion> ")" "{" <bloque> "}"
          | INFINITO "{" <bloque> "}"

# ENTRADA/SALIDA
<entrada_salida> ::= TRANSMITIR "(" <expresion> ")" ";"
                   | SEÑAL "(" <identificador> ")" ";"

# RETURN
<return> ::= VOLVER <expresion> ";" | VOLVER ";" | AGUJERO ";"

# EXPRESIONES
<expresion> ::= <expr_logica>
<expr_logica> ::= <expr_relacional> | <expr_logica> "&&" <expr_relacional>
<expr_relacional> ::= <expr_aritmetica> | <expr_aritmetica> <op_relacional> <expr_aritmetica>
<expr_aritmetica> ::= <termino> | <expr_aritmetica> "+" <termino> | <expr_aritmetica> "-" <termino>
<termino> ::= <factor> | <termino> "*" <factor> | <termino> "/" <factor>
<factor> ::= <numero> | <identificador> | <cadena> | "(" <expresion> ")" | "-" <factor>

# TERMINALES
<identificador> ::= letra (letra | digito)*  {máx 10 caracteres}
<numero> ::= digito+  {rango 0-100}
<cadena> ::= '"' cualquier_caracter* '"'

# PALABRAS RESERVADAS
NAVE, MISION, PUERTA, CAMINO, ORBITA, RUTA, INFINITO,
TRANSMITIR, SEÑAL, VOLVER, AGUJERO, HORIZONTE, CUANTICO,
DIMENSION, ESTACION
"""
