# Contexto del Proyecto - Compilador Inter_Lexer

## Descripción General
Proyecto de un compilador con 15 palabras reservadas inspiradas en la película Interstellar.

---

## Explicación y Requerimientos

Se programó un **Analizador Léxico en C++** usando Xcode en macOS, capaz de leer cualquier código fuente como entrada y clasificar cada elemento encontrado en las siguientes categorías.

### Tokens que reconoce el programa

#### 1. Identificadores
- Son los nombres de variables o funciones
- Acepta identificadores de hasta **10 caracteres**
- Primer carácter debe ser una **letra**
- Resto pueden ser letras o dígitos
- Si tiene más de 10 caracteres → **Error**

Ejemplos:
- `X` = Identificador válido
- `Contador` = Identificador válido
- `valorMuyLargoX` = Error: identificador demasiado largo

#### 2. Números enteros
- Reconoce únicamente números enteros sin signo
- Rango válido: **0 a 100**
- Fuera de rango → **Error**

Ejemplos:
- `50` = Número entero válido
- `100` = Número entero válido
- `150` = Error: número fuera de rango

#### 3. Cadenas de caracteres
- Textos entre comillas dobles
- Se clasifican según su contenido
- Se verifica si contienen la secuencia especial `asdfg`

Ejemplos:
- `"holaasdfg"` = Cadena válida (contiene asdfg)
- `"hola123"` = Cadena (letras y números)
- `"hello"` = Cadena (solo letras)

#### 4. Operadores aritméticos
- `+` = Operador suma
- `-` = Operador resta
- `*` = Operador multiplicación
- `/` = Operador división
- `:=` = Operador de asignación

#### 5. Operadores relacionales y símbolos
- `>=` = Símbolo mayor o igual
- `<=` = Símbolo menor o igual
- `<>` = Símbolo diferente
- `..` = Símbolo rango
- `>` = Símbolo mayor que
- `<` = Símbolo menor que
- `=` = Símbolo igual
- `{}` = Símbolos de bloque
- `[]` = Símbolos de arreglo
- `()` = Símbolos de agrupación
- `,` = Símbolo separador
- `;` = Símbolo fin de sentencia

#### 6. Palabras reservadas
Palabras con significado especial en el lenguaje. El programa original reconoce:
- `if`, `If`, `ifasdfg`, `Ifasdfg`
- `else`, `elseasdfg`
- `for`, `forasdfg`
- `print`, `printasdfg`
- `int`, `intasdfg`
- `asdfg`

---

## Cambios Realizados (En la versión C++)

### Librerías agregadas
```cpp
#include <regex>    // Para validar patrones
#include <map>      // Para diccionario de errores
```

### Tabla de errores (ErrorCode enum)
```cpp
enum class ErrorCode {
    None,
    IdentifierTooLong,
    InvalidIdentifier,
    NumberOutOfRange,
    UnterminatedString,
    UnknownSymbol,
    InvalidNumber
};

static const std::map<ErrorCode, std::string> ErrorTable = {
    {ErrorCode::IdentifierTooLong, "Identificador demasiado largo (max 10)"},
    {ErrorCode::InvalidIdentifier, "Identificador inválido"},
    {ErrorCode::NumberOutOfRange, "Número fuera de rango [0,100]"},
    {ErrorCode::UnterminatedString, "Cadena sin cierre"},
    {ErrorCode::UnknownSymbol, "Símbolo desconocido"},
    {ErrorCode::InvalidNumber, "Número inválido"}
};
```

### Estructura de Token mejorada
```cpp
struct Token {
    TokenType type;
    std::string lexeme;
    std::optional<int> numberValue;
    std::string note;
    ErrorCode errorCode;
    
    Token(TokenType t, std::string lex, std::optional<int> val = std::nullopt, 
          std::string n = "", ErrorCode ec = ErrorCode::None)
        : type(t), lexeme(std::move(lex)), numberValue(val), note(std::move(n)), errorCode(ec) {}
};
```

### Expresiones regulares
- **Identificadores**: `^[A-Za-z][A-Za-z0-9]*$` (empieza con letra)
- **Números**: `^[0-9]+$` (solo dígitos)

### Principio de análisis
El programa funciona **carácter a carácter** aplicando **"maximal munch"** por tipo de token.

Ejemplo:
- `1variable` → tokens: `[1]` (número) + `[variable]` (identificador)
- `12a3` → tokens: `[12]` (número) + `[a3]` (identificador)

---

## Decisión: Migración a Python + PLY

Se evalúa migrar a **Python + VS Code + PLY** para:
- Simplificar el análisis sintáctico
- Facilitar pruebas
- Consideración: compilador inicialmente de **consola**
- Posible interfaz gráfica ligera (Tkinter o PyQt)

---

## 15 Palabras Reservadas Personalizadas (Tema: Interstellar)

Reemplazan las clásicas (`if`, `while`, `for`, etc.):

### Condicionales (2 palabras)
- `PUERTA` → `if`
- `CAMINO` → `else`

### Ciclos (2 palabras)
- `ORBITA` → `while`
- `TRAYECTORIA` → `for`

### Funciones y bloques (3 palabras)
- `MISION` → `function`
- `VOLVER` → `return`
- `AGUJERO` → `end`

### Variables y operaciones (3 palabras)
- `NAVE` → `var`
- `TRANSMITIR` → `print`
- `SEÑAL` → `input`

### Estructuras de datos (2 palabras)
- `DIMENSION` → `class` / `struct`
- `ESTACION` → `module` (bloque de código/namespace)

### Control de flujo adicional (3 palabras)
- `HORIZONTE` → `break`
- `CUANTICO` → `switch`
- `TIEMPORELATIVO` → `while true` (bucle infinito)

### **TOTAL: 15 PALABRAS RESERVADAS**

---

## Estado Actual del Proyecto

- ✅ Analizador léxico avanzado en C++ (Xcode) existente
- ✅ Reconoce identificadores, números, cadenas, operadores, símbolos y palabras reservadas
- ✅ Implementa validaciones: identificadores <= 10 caracteres, números en rango [0,100], cadenas cerradas
- ✅ Maneja tabla de errores con tipos específicos
- ✅ 15 palabras reservadas definidas (Interstellar theme)

---

## Objetivos del Compilador Inter_Lexer

1. Reconocer las 15 palabras reservadas personalizadas
2. Generar tokens y tablas de símbolos/errores
3. Implementar gramática en BNF/EBNF
4. Ejecutar pruebas con programas válidos y erróneos
5. Documentar todo en:
   - Manual de usuario
   - Documento técnico

---

## Consideraciones Importantes

### Análisis carácter a carácter (maximal munch)
El programa funciona carácter por carácter y aplica el principio de "maximal munch" por tipo de token.

Casos especiales:
- `1variable` se tokeniza como `"1"` (número válido) + `"variable"` (identificador válido)
- `12a3` se tokeniza como `"12"` (número válido) + `"a3"` (identificador válido)

No se interpretan como un único token inválido, sino como tokens válidos consecutivos. Esto coincide con el comportamiento típico de muchos analizadores léxicos.

---

## Próximos Pasos

1. ✅ Definir las 15 palabras reservadas personalizadas
2. Migrar a Python + PLY
3. Implementar analizador léxico en Python
4. Crear analizador sintáctico
5. Desarrollar pruebas unitarias
6. Documentación completa

---

## FASE 2: GRAMÁTICA BNF/EBNF Y ANALIZADOR SINTÁCTICO

### Estado Actual
✅ **COMPLETADO** - Gramática formal e implementación de parser

### Descripción de la Fase

Se implementó la **Fase 2** del compilador Inter_Lexer con gramática formal y análisis sintáctico.

### 1. Definición de Gramática BNF/EBNF Completa

Archivo: `src/grammar.py`

**Estructura general:**
```
<programa> ::= <bloque> | <programa> <bloque>
<bloque> ::= <declaracion> | <sentencia> | <funcion>
```

**Declaraciones:**
```
<declaracion> ::= NAVE <identificador> ":=" <expresion> ";"
```

**Condicionales:**
```
<condicional> ::= PUERTA "(" <expresion> ")" "{" <bloque> "}"
                | PUERTA "(" <expresion> ")" "{" <bloque> "}" CAMINO "{" <bloque> "}"
```

**Bucles:**
```
<bucle> ::= ORBITA "(" <expresion> ")" "{" <bloque> "}"
          | RUTA "(" <asignacion> ";" <expresion> ";" <asignacion> ")" "{" <bloque> "}"
          | INFINITO "{" <bloque> "}"
```

**Entrada/Salida:**
```
<entrada_salida> ::= TRANSMITIR "(" <expresion> ")" ";"
                   | SEÑAL "(" <identificador> ")" ";"
```

**Funciones:**
```
<funcion> ::= MISION <identificador> "(" <parametros> ")" "{" <bloque> "}"
            | MISION <identificador> "(" ")" "{" <bloque> "}"
```

**Expresiones con precedencia correcta:**
```
<expresion> ::= <expr_logica>
<expr_logica> ::= <expr_relacional> | <expr_logica> "&&" <expr_relacional>
<expr_relacional> ::= <expr_aritmetica> | <expr_aritmetica> <op_rel> <expr_aritmetica>
<expr_aritmetica> ::= <termino> | <expr_aritmetica> "+" <termino> | ...
<termino> ::= <factor> | <termino> "*" <factor> | ...
<factor> ::= <numero> | <identificador> | <cadena> | "(" <expresion> ")" | "-" <factor>
```

### 2. Árbol de Sintaxis Abstracta (AST)

Archivo: `src/ast_nodes.py`

**17 tipos de nodos implementados:**

**Estructura:**
- `Program` - Nodo raíz
- `Declaration` - NAVE x := 5;
- `Assignment` - x := 5;
- `FunctionDeclaration` - MISION nombre(...) {...}

**Operaciones:**
- `BinaryOp` - a + b, x > 5, etc.
- `UnaryOp` - -a, +b
- `FunctionCall` - nombre(args)

**Estructuras de Control:**
- `IfStatement` - PUERTA (cond) {...} [CAMINO {...}]
- `WhileLoop` - ORBITA (cond) {...}
- `ForLoop` - RUTA (init; cond; update) {...}
- `InfiniteLoop` - INFINITO {...}
- `SwitchStatement` - CUANTICO (expr) {...}
- `BreakStatement` - HORIZONTE;
- `ReturnStatement` - VOLVER [expr]; / AGUJERO;

**Entrada/Salida:**
- `PrintStatement` - TRANSMITIR (expr);
- `InputStatement` - SEÑAL (var);

**Valores:**
- `Identifier` - Variable
- `Number` - Constante numérica
- `String` - Cadena de texto

### 3. Analizador Sintáctico (Parser)

Archivo: `src/parser.py` (~250 líneas)

**Características:**

- **Parser recursivo descendente** - Construye AST a partir de tokens
- **Precedencia de operadores correcta:**
  1. Lógico (||, &&)
  2. Relacional (>, <, >=, <=, =, <>)
  3. Aritmético (+, -)
  4. Multiplicativo (*, /)
  5. Unario (-, +)
  6. Primario (números, identificadores, parentizadas)

- **Detección de errores sintácticos** con reportes específicos
- **Soporta todas las estructuras** de Inter_Lexer

**Métodos principales:**
- `parse()` - Entrada principal
- `parse_statement()` - Sentencias generales
- `parse_expression()` - Expresiones con precedencia
- `parse_declaration()`, `parse_if_statement()`, `parse_while_loop()`, etc.

### 4. Generador de Árboles de Derivación

Archivo: `src/derivation_tree.py`

**Funcionalidades:**

- **Visualización ASCII** del árbol en consola
- **Colorización por tipo:**
  - Magenta: Palabras clave y estructuras de control
  - Verde: Números, identificadores, valores
  - Amarillo: Operaciones
  - Cian: Entrada/salida

- **Estadísticas del árbol:**
  - Nodos totales
  - Nodos hoja
  - Profundidad máxima
  - Tipos de nodos distintos

- **Muestra gramática BNF** en formato legible

### 5. Integración en inter_lexer.py

Archivo: `inter_lexer.py` actualizado

El compilador ahora ejecuta **5 pasos de análisis:**

1. ✅ **Paso 1: Tokens** - Tokenización del código fuente
2. ✅ **Paso 2: Tabla de Símbolos** - Tabla con IDs pares (0, 2, 4, ...)
3. ✅ **Paso 3: Código Reemplazado por IDs** - Código fuente sustituido por identificadores numéricos
4. ✅ **Paso 4: Tabla de Errores** - Errores léxicos encontrados
5. ✅ **Paso 5: Análisis Sintáctico** - **NUEVO** - Gramática BNF + Árbol de derivación

### Ejemplo de Funcionamiento

**Entrada:**
```
NAVE x := 5;
TRANSMITIR (x);
```

**Salida (Paso 5 - Análisis Sintáctico):**

Gramática BNF (muestra las reglas de producción)

Árbol de Derivación:
```
┌─ Árbol de Derivación
└── Programa
    ├── Declaración[x]
    │   └── Número: 5
    └── Transmitir
        └── Identificador: x
```

Estadísticas:
```
Nodos totales: 5
Nodos hoja: 2
Profundidad máxima: 2
Tipos de nodos: 5
```

### Validaciones Implementadas

✅ **Precedencia de operadores:** Lógico → Relacional → Aritmético  
✅ **Estructura de bloques:** Reconoce { ... }  
✅ **Expresiones:** Soporta operandos unarios y binarios  
✅ **Detección de errores:** Reporta token inesperado  
✅ **Colores temáticos:** Diferencia visualmente tipos de nodos  
✅ **Recursión descendente:** Implementación estándar de parsing

### Archivos Creados/Modificados

| Archivo | Tipo | Descripción |
|---------|------|-------------|
| `src/grammar.py` | Nuevo | Definición formal BNF/EBNF |
| `src/ast_nodes.py` | Nuevo | 17 tipos de nodos del AST |
| `src/parser.py` | Nuevo | Parser recursivo descendente |
| `src/derivation_tree.py` | Nuevo | Visualizador de árboles y gramática |
| `inter_lexer.py` | Modificado | Agregado Paso 5 (análisis sintáctico) |

### Próximas Fases (Pendiente)

- **Fase 3:** Analizador Semántico (type checking, scope validation)
- **Fase 4:** Tests con pytest
- **Fase 5:** Documentación final y manual de usuario

---

## Cambios de Branding - Migración Completa a "Inter_Lexer"

### Cambios Realizados (29 Abril 2026)

Se completó la migración de nombres del proyecto de "AstroLang" a "Inter_Lexer" en toda la base de código:

#### Archivos Renombrados
- `main.py` → `inter_lexer.py` (archivo principal ejecutable)
- `GUIA_USO.md` → `INTER_LEXER_GUIA.md` (guía de uso)

#### Referencias Actualizadas
- **26 referencias** de "AstroLang" reemplazadas por "Inter_Lexer" en:
  - `inter_lexer.py` - Comentarios, docstrings y salida
  - `README.md` - Descripción del proyecto
  - `contexto.md` - Documentación interna
  - `ESPECIFICACION.md` - Requisitos técnicos
  - `INDICE.md` - Índice del proyecto
  - `INTER_LEXER_GUIA.md` - Guía de usuario
  - `PALABRAS_RESERVADAS.md` - Referencia léxica
  - `INICIO.txt` - Notas de inicio

### Verificación
✅ 0 referencias de "AstroLang" restantes  
✅ 26 referencias de "Inter_Lexer" confirmadas  
✅ Funcionalidad del compilador verificada (tests ejecutados exitosamente)

### Próximo Paso
Push del proyecto a repositorio GitHub "inter_lexer" con repositorio limpio y profesional.

