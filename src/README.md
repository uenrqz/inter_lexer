# Analizador Léxico de Inter_Lexer (Python)

## Descripción

Implementación en Python del analizador léxico para el compilador Inter_Lexer, migrado desde C++ a Python 3.8+ se inica el programa en consola con ¨./inter_lexer.py¨.

## Archivos

### `tokens.py`
Definiciones de tipos y estructuras de tokens:
- **`TokenType`**: Enumeración de tipos de token
- **`Token`**: Dataclass que representa un token
- **`RESERVED_WORDS`**: Diccionario de 15 palabras reservadas
- **`OPERATORS`**: Operadores aritméticos y asignación
- **`RELATIONAL_SYMBOLS`**: Símbolos relacionales
- **`SIMPLE_SYMBOLS`**: Símbolos simples
- **`SymbolTable`**: Tabla de símbolos con IDs pares

### `errors.py`
Manejo de errores durante el análisis léxico:
- **`ErrorCode`**: Códigos de error (E001-E006)
- **`LexerError`**: Estructura de error con contexto
- **`ErrorTable`**: Tabla para almacenar errores

### `lexer.py`
Clase principal del analizador léxico:
- **`Lexer`**: Clase que implementa el análisis carácter a carácter
- Métodos de lectura especializados para cada tipo de token
- Principio de **Maximal Munch** implementado
- Manejo automático de tabla de símbolos y errores

### `__init__.py`
Exporta las clases principales para importación fácil.

## Uso

### Importación
```python
from src.lexer import Lexer
from src.tokens import Token, TokenType
from src.errors import ErrorCode, LexerError
```

### Análisis Básico
```python
# Crear lexer con código fuente
lexer = Lexer("PUERTA x > 50")

# Tokenizar
tokens = lexer.tokenize()

# Imprimir resultados
lexer.print_full_report()
```

### Acceso a Resultados
```python
# Tokens
for token in lexer.tokens:
    print(token)

# Tabla de símbolos
for token in lexer.symbol_table.get_all_tokens():
    print(f"ID {lexer.symbol_table.tokens[token.lexeme][0]}: {token.lexeme}")

# Errores
if lexer.error_table.has_errors():
    for error in lexer.error_table.get_errors():
        print(f"{error.code.value}: {error.message}")
```

## Validaciones Implementadas

### Identificadores
- Máximo 10 caracteres
- Primer carácter debe ser letra (A-Z, a-z)
- Resto: letras o dígitos (0-9)
- Error: `IdentifierTooLong` o `InvalidIdentifier`

### Números
- Rango válido: 0-100
- Solo dígitos sin signo
- Error: `NumberOutOfRange` o `InvalidNumber`

### Cadenas
- Delimitadas por comillas dobles (`"`)
- Clasificadas por contenido
- Se verifica secuencia "asdfg"
- Error: `UnterminatedString`

### Operadores y Símbolos
- Operadores: `+`, `-`, `*`, `/`, `:=`
- Relacionales: `>=`, `<=`, `<>`, `..`, `>`, `<`, `=`
- Bloques: `{`, `}`
- Arreglos: `[`, `]`
- Agrupación: `(`, `)`
- Separadores: `,`, `;`
- Error: `UnknownSymbol`

## Códigos de Error

| Código | Nombre | Descripción |
|--------|--------|-------------|
| E001 | IdentifierTooLong | Identificador > 10 caracteres |
| E002 | InvalidIdentifier | Identificador no válido |
| E003 | NumberOutOfRange | Número fuera [0,100] |
| E004 | UnterminatedString | Cadena sin cierre |
| E005 | UnknownSymbol | Símbolo desconocido |
| E006 | InvalidNumber | Número con formato inválido |

## Ejemplo Completo

```python
from src.lexer import Lexer

# Código con error
code = """
NAVE x := 150
variableMuyLargaX := 5
"""

lexer = Lexer(code)
lexer.tokenize()

# Mostrar reporte
lexer.print_full_report()
```

**Salida:**
```
========== TOKENS ==========
Palabra reservada NAVE
Identificador x
Operador :=
ERROR [E003] - Número fuera de rango [0,100]: 150
ERROR [E001] - Identificador demasiado largo (max 10): variableMuyLargaX
Identificador x
Operador :=
Número entero 5

========== TABLA DE SÍMBOLOS ==========
...

========== TABLA DE ERRORES ==========
E003 - Número fuera de rango [0,100]: 150
E001 - Identificador demasiado largo (max 10): variableMuyLargaX
```

## Características Principales

✅ **Reconocimiento de 15 palabras reservadas** (tema Interstellar)
✅ **Validación de identificadores** (máx 10 caracteres)
✅ **Validación de números** (rango 0-100)
✅ **Cadenas entre comillas dobles**
✅ **Operadores y símbolos** multi-carácter (Maximal Munch)
✅ **Tabla de símbolos con IDs pares**
✅ **Tabla de errores con códigos específicos**
✅ **Reportes formateados**
✅ **Tracking de línea y columna**

## Próximas Etapas

- [ ] Analizador Sintáctico (Parser)
- [ ] Analizador Semántico
- [ ] Generación de código intermedio
- [ ] Pruebas unitarias completas
- [ ] Documentación técnica

---

**Versión**: 1.0  
**Fecha**: 28 de Abril, 2026  
**Estado**: Lexer completado y funcional ✅
