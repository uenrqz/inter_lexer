# Documento Técnico - Compilador Inter_Lexer

**Proyecto:** Inter_Lexer - Compilador Inspirado en Interstellar  
**Versión:** 1.0  
**Fecha:** Mayo de 2026  
**Autor:** Ulises Pineda Enríquez  
**Semestre:** 7mo - Compiladores

---

## 📋 Índice

1. [Resumen Ejecutivo](#resumen-ejecutivo)
2. [Explicación del Lenguaje](#explicación-del-lenguaje)
3. [Especificación Léxica](#especificación-léxica)
4. [Expresiones Regulares](#expresiones-regulares)
5. [Gramática BNF/EBNF](#gramática-bnfebnf)
6. [Tabla de Símbolos](#tabla-de-símbolos)
7. [Tabla de Errores](#tabla-de-errores)
8. [Árboles de Derivación](#árboles-de-derivación)
9. [Ejemplos de Análisis](#ejemplos-de-análisis)
10. [Casos de Prueba](#casos-de-prueba)
11. [Conclusiones](#conclusiones)

---

## Resumen Ejecutivo

**Inter_Lexer** es un compilador educativo con análisis léxico, sintáctico y semántico completo. Implementa un lenguaje de programación personalizado con **18 palabras reservadas** temáticas inspiradas en la película *Interstellar*.

**Características principales:**
- ✅ Reconocimiento de 6 categorías de tokens
- ✅ Validación con 6 códigos de error
- ✅ Análisis sintáctico con precedencia de operadores
- ✅ Análisis semántico con type checking
- ✅ Ejecución de código compilado
- ✅ Generación de AST y árboles de derivación
- ✅ Comentarios de línea con `#`

---

## Explicación del Lenguaje

### 1. Propósito y Contexto

Inter_Lexer nace como proyecto académico para demostrar la construcción de un compilador desde cero. A diferencia de lenguajes estándar, utiliza nomenclatura temática extraída de la película *Interstellar*, haciendo el aprendizaje más memorable.

**Equivalencias básicas:**
- `PUERTA` ↔ `if` (condicional, puerta a otra dimensión)
- `ORBITA` ↔ `while` (bucle circular)
- `TRANSMITIR` ↔ `print` (enviar mensaje a través del espacio)

### 2. Categorías Léxicas

Inter_Lexer reconoce y clasifica 6 categorías principales de tokens:

#### **Identificadores**
- Nombres de variables y funciones
- Patrón: `[A-Za-z][A-Za-z0-9]*`
- Restricción: máximo 10 caracteres
- Ejemplo: `contador`, `x`, `totalSuma`

#### **Números Enteros**
- Solo positivos sin signo
- Patrón: `[0-9]+`
- Rango válido: 0-100 (inclusive)
- Ejemplo: `50`, `0`, `100`

#### **Cadenas de Caracteres**
- Texto entre comillas dobles
- Delimitador: `"`
- Clasificación por contenido (letras, números, especiales)
- Ejemplo: `"hola"`, `"dato123"`

#### **Operadores**
- Aritméticos: `+`, `-`, `*`, `/`
- Asignación: `:=`
- Ejemplo: `x := 5 + 3`

#### **Operadores Relacionales**
- Comparación: `>`, `<`, `>=`, `<=`, `=`, `<>`
- Rango: `..`
- Ejemplo: `i := 1 .. 10`

#### **Símbolos**
- Agrupación: `(`, `)`
- Bloques: `{`, `}`
- Arreglos: `[`, `]`
- Separadores: `,`, `;`

#### **Palabras Reservadas (18)**
- Condicionales: `PUERTA`, `CAMINO`
- Ciclos: `ORBITA`, `RUTA`
- Funciones: `MISION`, `VOLVER`, `AGUJERO`
- E/S: `TRANSMITIR`, `SEÑAL`
- Variables: `NAVE`
- **Tipos:** `TIEMPO` (int), `VERDAD` (boolean), `MENSAJE` (string)
- Estructuras: `DIMENSION`, `ESTACION`
- Control: `HORIZONTE`, `CUANTICO`, `INFINITO`

---

## Especificación Léxica

### 1. Validaciones por Token

| Token | Patrón | Restricción | Error |
|-------|--------|-------------|-------|
| Identificador | `^[A-Za-z][A-Za-z0-9]*$` | Max 10 chars | E001 |
| Número | `^[0-9]+$` | Rango 0-100 | E003 |
| Cadena | Entre `"` | Debe cerrarse | E004 |
| Símbolo | Permitidos | Lista fija | E005 |
| Palabra Clave | En tabla | Case-sensitive | - |

### 2. Análisis Léxico (Lexer)

El analizador léxico funciona **carácter a carácter** aplicando el principio de **maximal munch**:

1. Intenta reconocer la secuencia más larga posible
2. Prioriza operadores multi-carácter (`:=` antes que `:` o `=`)
3. Finaliza token cuando no puede continuar

**Ejemplo de tokenización:**
```
Entrada: "1variable"
Paso 1:  Lee "1" → número válido → finaliza con [1]
Paso 2:  Lee "variable" → identificador válido → [variable]
Salida:  Tokens: [1], [variable]
```

### 3. Tabla de Símbolos (Symbol Table)

Registra cada token único encontrado con:
- **ID**: Número par secuencial (0, 2, 4, 6, ...)
- **Lexema**: Texto del token
- **Tipo**: Categoría (identificador, palabra clave, número, etc.)
- **Nota**: Información adicional (significado de palabras clave, etc.)

**Ejemplo:**
```
ID │ Lexema     │ Tipo              │ Nota
─────────────────────────────────────────────
0  │ PUERTA     │ Palabra Reservada │ if
2  │ x          │ Identificador     │
4  │ >          │ Símbolo           │ Mayor que
6  │ 50         │ Número            │ Valor: 50
```

---

## Expresiones Regulares

Las validaciones de tokens se implementan usando patrones regex:

### Identificadores
```regex
^[A-Za-z][A-Za-z0-9]*$
```
- Comienza con letra (mayúscula o minúscula)
- Continúa con letras o dígitos
- Sin caracteres especiales

### Números
```regex
^[0-9]+$
```
- Solo dígitos
- Sin signo
- Sin punto decimal (solo enteros)

### Validación de Rango
```
if value >= 0 AND value <= 100 then VÁLIDO
else ERROR: Número fuera de rango
```

### Palabras Reservadas
```
["PUERTA", "CAMINO", "ORBITA", "RUTA", "MISION", 
 "VOLVER", "AGUJERO", "NAVE", "TRANSMITIR", "SEÑAL",
 "DIMENSION", "ESTACION", "HORIZONTE", "CUANTICO", "INFINITO"]
```

---

## Gramática BNF/EBNF

Define la estructura sintáctica válida de Inter_Lexer:

### Estructura General
```
<programa> ::= <bloque> | <programa> <bloque>

<bloque> ::= <declaracion> 
           | <sentencia>
           | <funcion>

<declaracion> ::= NAVE <identificador> ":=" <expresion> ";"

<sentencia> ::= <asignacion> 
              | <condicional>
              | <bucle>
              | <entrada_salida>
              | <retorno>
              | HORIZONTE ";"
```

### Condicionales
```
<condicional> ::= PUERTA "(" <expresion> ")" <bloque> [CAMINO <bloque>] AGUJERO
```

### Ciclos
```
<bucle_while> ::= ORBITA "(" <expresion> ")" <bloque> AGUJERO

<bucle_for> ::= RUTA <asignacion> ".." <expresion> <bloque> AGUJERO

<bucle_infinito> ::= INFINITO <bloque> AGUJERO
```

### Funciones
```
<funcion> ::= MISION <identificador> "(" [<parametros>] ")" <bloque> AGUJERO

<parametros> ::= <identificador> | <parametros> "," <identificador>

<retorno> ::= VOLVER ["(" <expresion> ")"] ";" | AGUJERO ";"
```

### Expresiones con Precedencia
```
<expresion> ::= <expr_logica>

<expr_logica> ::= <expr_relacional> 
                | <expr_logica> "&&" <expr_relacional>
                | <expr_logica> "||" <expr_relacional>

<expr_relacional> ::= <expr_aritmetica>
                    | <expr_aritmetica> <op_relacional> <expr_aritmetica>

<op_relacional> ::= ">" | "<" | ">=" | "<=" | "=" | "<>"

<expr_aritmetica> ::= <termino>
                    | <expr_aritmetica> "+" <termino>
                    | <expr_aritmetica> "-" <termino>

<termino> ::= <factor>
            | <termino> "*" <factor>
            | <termino> "/" <factor>

<factor> ::= <numero>
           | <identificador>
           | <cadena>
           | "(" <expresion> ")"
           | "-" <factor>
           | "+" <factor>

<numero> ::= [0-9]+
<identificador> ::= [A-Za-z][A-Za-z0-9]*
<cadena> ::= "\"" [^"]* "\""
```

**Precedencia de operadores (mayor a menor):**
1. Primario: `()`, literales, identificadores
2. Unario: `-`, `+`
3. Multiplicativo: `*`, `/`
4. Aditivo: `+`, `-`
5. Relacional: `>`, `<`, `>=`, `<=`, `=`, `<>`
6. Lógico: `&&`, `||`

---

## Tabla de Símbolos

### Estructura Interna

Cada símbolo en la tabla contiene:

```
Symbol {
    name: string              // Nombre del símbolo
    dtype: DataType          // Tipo de dato (int, string, bool, void)
    kind: SymbolKind         // Tipo (variable, función, parámetro)
    line: int                // Línea donde se declara
    column: int              // Columna donde se declara
    is_initialized: bool     // ¿Ha sido inicializado?
    scope_level: int         // Nivel de scope (0 = global)
}
```

### Gestión de Scopes

Inter_Lexer implementa **scopes anidados** con un stack de tablas:

```
Scope Global (nivel 0)
├─ variable x (int)
├─ función calcular()
│  └─ Scope Función (nivel 1)
│     ├─ parámetro n (int)
│     └─ variable resultado (int)
└─ variable suma (int)
```

### Ejemplo de Tabla en Acción

**Código:**
```
NAVE x := 100;
MISION procesar (n)
  NAVE resultado := n * 2
  TRANSMITIR (resultado)
AGUJERO
```

**Tabla Resultante:**
```
SCOPE GLOBAL (Nivel 0)
─────────────────────────────────────────────
Nombre        │ Tipo     │ Clase      │ Init
─────────────────────────────────────────────
x             │ int      │ variable   │ ✓
procesar      │ void     │ función    │ ✓

SCOPE FUNCIÓN: procesar (Nivel 1)
─────────────────────────────────────────────
Nombre        │ Tipo     │ Clase      │ Init
─────────────────────────────────────────────
n             │ int      │ parámetro  │ ✓
resultado     │ int      │ variable   │ ✓
```

---

## Tabla de Errores

### Códigos de Error Léxicos

| Código | Error | Causa | Ejemplo | Solución |
|--------|-------|-------|---------|----------|
| E001 | IdentifierTooLong | Identificador > 10 chars | `variableMuyLargaX` | Reducir a ≤ 10 |
| E002 | InvalidIdentifier | No empieza con letra | `1variable` | Empezar con letra |
| E003 | NumberOutOfRange | Número ∉ [0,100] | `150` | Usar 0-100 |
| E004 | UnterminatedString | Cadena sin cierre | `"texto` | Cerrar con `"` |
| E005 | UnknownSymbol | Símbolo inválido | `@` | Usar símbolos válidos |
| E006 | InvalidNumber | Formato numérico inválido | `12.34` | Solo enteros |

### Códigos de Error Sintácticos

| Código | Error | Causa |
|--------|-------|-------|
| S001 | Token Faltante | Falta operador o símbolo esperado |
| S002 | Token Inesperado | Token no esperado en contexto |
| S003 | Fin Prematuro | Fin de entrada inesperado |

### Códigos de Error Semánticos

| Código | Error | Causa |
|--------|-------|-------|
| Sem001 | Variable Undefined | Uso de variable no declarada |
| Sem002 | Type Mismatch | Tipos incompatibles en operación |
| Sem003 | Duplicate Declaration | Variable ya declarada |
| Sem004 | Function Undefined | Llamada a función no definida |

### Ejemplo de Reporte de Errores

**Código con errores:**
```
NAVE variableMuyLargaX := 150
valor @ invalido
TRANSMITIR "sin cierre
```

**Salida de errores:**
```
📌 ERRORES LÉXICOS
─────────────────────────────────────────────
CÓDIGO    MENSAJE                      LEXEMA
─────────────────────────────────────────────
E001      Identificador demasiado...   variableMuyLargaX
E003      Número fuera de rango        150
E005      Símbolo desconocido          @
E004      Cadena sin comilla de...     "sin cierre
```

---

## Árboles de Derivación

### Estructura del AST

Inter_Lexer genera un **Árbol de Sintaxis Abstracta (AST)** con 17 tipos de nodos:

**Nodos de control de flujo:**
- `IfStatement` - Estructura condicional
- `WhileLoop` - Bucle while
- `ForLoop` - Bucle for
- `InfiniteLoop` - Bucle infinito
- `BreakStatement` - Quiebre de bucle

**Nodos de operaciones:**
- `BinaryOp` - Operaciones binarias (+, -, *, /, &&, ||, etc.)
- `UnaryOp` - Operaciones unarias (-, +)
- `FunctionCall` - Llamada a función

**Nodos de definición:**
- `Declaration` - Declaración de variable
- `Assignment` - Asignación
- `FunctionDeclaration` - Definición de función

**Nodos de valores:**
- `Identifier` - Variable/función
- `Number` - Constante numérica
- `String` - Cadena de texto

**Nodos de E/S:**
- `PrintStatement` - TRANSMITIR
- `InputStatement` - SEÑAL

### Visualización de Árbol

**Código:**
```
NAVE x := 50;
TRANSMITIR (x);
```

**Árbol de Derivación:**
```
┌─ Árbol de Derivación
└── Programa
    ├── Asignación[x]
    │   └── Número: 50
    └── Transmitir
        └── Identificador: x
```

**Estadísticas:**
- Nodos totales: 5
- Nodos hoja: 2
- Profundidad máxima: 2
- Tipos de nodos distintos: 3

---

## Ejemplos de Análisis

### Ejemplo 1: Operación Aritmética Simple

**Código fuente:**
```
# División
total := 100;
partes := 4;
resultado := total / partes;
TRANSMITIR (resultado);
```

**Fase 1: Análisis Léxico**
```
Tokens identificados:
- Identificador: total
- Operador: :=
- Número: 100
- Símbolo: ;
- Identificador: partes
- Operador: :=
- Número: 4
- Símbolo: ;
- Identificador: resultado
- Operador: :=
- Identificador: total
- Operador: /
- Identificador: partes
- Símbolo: ;
- Palabra reservada: TRANSMITIR
- Símbolo: (
- Identificador: resultado
- Símbolo: )
- Símbolo: ;
```

**Fase 2: Análisis Sintáctico**
```
AST generado:
- Programa
  - Asignación[total]: 100
  - Asignación[partes]: 4
  - Asignación[resultado]: OperaciónBinaria[total / partes]
  - Transmitir: Identificador[resultado]
```

**Fase 3: Análisis Semántico**
```
Tabla de Símbolos:
├─ total (int, ✓ inicializado)
├─ partes (int, ✓ inicializado)
└─ resultado (int, ✓ inicializado)

Tipos compatibles:
✓ int / int → int
✓ Transmitir(int) → válido
```

**Fase 4: Ejecución**
```
Resultado: 25
```

### Ejemplo 2: Condicional con Lógica

**Código:**
```
edad := 25;
tieneCarnet := 1;
PUERTA (edad >= 18 && tieneCarnet = 1)
  TRANSMITIR "Puede conducir"
CAMINO
  TRANSMITIR "No puede conducir"
AGUJERO
```

**AST:**
```
Programa
├─ Asignación[edad]: 25
├─ Asignación[tieneCarnet]: 1
└─ IfStatement
   ├─ Condición: OperaciónBinaria[&&]
   │  ├─ OperaciónBinaria[edad >= 18]
   │  └─ OperaciónBinaria[tieneCarnet = 1]
   ├─ Bloque Then: Transmitir("Puede conducir")
   └─ Bloque Else: Transmitir("No puede conducir")
```

**Salida:**
```
Puede conducir
```

---

## Casos de Prueba

### Prueba 1: Código Válido - Suma

```
x := 5;
y := 10;
z := x + y;
TRANSMITIR (z);
```

✅ **Resultado esperado:** `15` sin errores

### Prueba 2: Código Válido - Bucle

```
RUTA i := 1 .. 5
  TRANSMITIR (i)
AGUJERO
```

✅ **Resultado esperado:** `1 2 3 4 5` sin errores

### Prueba 3: Error Léxico - Identificador Largo

```
NAVE variableMuyLargaXXXXX := 50
```

❌ **Error esperado:** E001 - Identificador demasiado largo

### Prueba 4: Error Léxico - Número Fuera de Rango

```
NAVE x := 150
```

❌ **Error esperado:** E003 - Número fuera de rango [0,100]

### Prueba 5: Error Léxico - Cadena Sin Cierre

```
TRANSMITIR "hola
```

❌ **Error esperado:** E004 - Cadena sin comilla de cierre

### Prueba 6: Error Semántico - Variable Indefinida

```
TRANSMITIR (variableNoDeclarada)
```

❌ **Error esperado:** Sem001 - Variable no definida

### Prueba 7: Error Sintáctico - Token Faltante

```
PUERTA (x > 50
  TRANSMITIR (x)
AGUJERO
```

❌ **Error esperado:** S001 - Token faltante (paréntesis)

---

## Conclusiones

### Logros Alcanzados

✅ **Fase 1: Análisis Léxico** - Completado
- 6 categorías de tokens reconocidas
- Validaciones exhaustivas implementadas
- 6 códigos de error específicos

✅ **Fase 2: Análisis Sintáctico** - Completado
- Gramática BNF/EBNF formalizada
- Parser recursivo descendente implementado
- 17 tipos de nodos AST operacionales

✅ **Fase 3: Análisis Semántico** - Completado
- Type checking implementado
- Gestión de scopes funcional
- 4 códigos de error semántico

✅ **Fase 4: Ejecución** - Completado
- Intérprete de AST operacional
- TRANSMITIR ejecuta y muestra resultados
- Comentarios con `#` soportados

### Limitaciones Actuales

- Rango de números restringido a [0,100]
- No hay soporte para tipos flotantes
- No hay módulos o namespaces avanzados
- No hay optimizaciones de compilación

### Posibles Extensiones Futuras

1. **Tipos de datos avanzados:** float, boolean, arrays
2. **Funciones de biblioteca estándar:** sqrt(), print con formato
3. **Manejo de excepciones:** try/catch
4. **Modularización:** imports, exports
5. **Optimización:** dead code elimination, constant folding

### Reflexión Final

Inter_Lexer demuestra que un compilador funcional puede construirse desde principios fundamentales con arquitectura modular y clara separación de fases. La temática *Interstellar* no solo hace el proyecto memorable, sino que refuerza la idea de que los compiladores, como viajes espaciales, requieren planificación cuidadosa y ejecución precisa en cada etapa.

---

**Documento técnico completado**  
**Fecha:** Mayo de 2026  
**Versión final:** 1.0
