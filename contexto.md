# Contexto del Proyecto - Compilador AstroLang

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

## Objetivos del Compilador AstroLang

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
