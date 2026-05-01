# Explicación de la Lógica del Compilador Inter_Lexer

**Para:** Presentación Visual y Video Educativo  
**Tema:** Arquitectura y Flujo de Compilación  
**Versión:** 1.0  
**Fecha:** Mayo de 2026

---

## 🎬 Índice del Video

1. **Introducción al Compilador** (2 min)
2. **Arquitectura General** (3 min)
3. **Fase 1: Análisis Léxico** (5 min)
4. **Fase 2: Análisis Sintáctico** (5 min)
5. **Fase 3: Análisis Semántico** (4 min)
6. **Fase 4: Ejecución** (3 min)
7. **Ejemplo Completo en Acción** (4 min)

**Duración total:** ~25 minutos

---

## 📺 Introducción al Compilador (2 min)

### ¿Qué es Inter_Lexer?

Inter_Lexer es un compilador educativo que **traduce código** escrito en un lenguaje personalizado a **instrucciones que la computadora puede ejecutar**.

### Analogía Simple

```
┌──────────────┐         ┌──────────────┐         ┌──────────────┐
│ Código Fuente│  ────▶  │  Compilador  │  ────▶  │   Resultado  │
│   (Inter)    │         │ (4 Fases)    │         │  (Ejecución) │
└──────────────┘         └──────────────┘         └──────────────┘

Ejemplo:
x := 5;                      Identifica: variable x
y := 10;          ────▶      variable y         ────▶  x = 5
z := x + y;                  suma x + y                y = 10
TRANSMITIR (z);              imprime z                 z = 15
                                                       Salida: 15
```

### ¿Por Qué Cuatro Fases?

Cada fase resuelve un problema diferente:

```
FASE 1: ¿Este texto es válido?
        → Identifica palabras (18 palabras reservadas), números, símbolos

FASE 2: ¿La estructura tiene sentido?
        → Verifica que el código siga las reglas gramaticales

FASE 3: ¿Los tipos son compatibles?
        → Valida que las operaciones sean correctas (TIEMPO, VERDAD, MENSAJE)

FASE 4: ¿Cómo ejecuto esto?
        → Corre el programa y genera resultados
```

---

## 🏗️ Arquitectura General (3 min)

### Flujo de Compilación Visual

```
┌─────────────────────────────────────────────────────────────────┐
│                        ENTRADA: Código Fuente                    │
│                                                                  │
│  x := 5;                                                         │
│  y := 10;                                                        │
│  z := x + y;                                                     │
│  TRANSMITIR (z);                                                 │
└─────────────────────────────────────────────────────────────────┘
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│  FASE 1: ANÁLISIS LÉXICO (Lexer)                                │
│  ¿Reconozco estos símbolos?                                     │
│                                                                  │
│  Genera: TOKENS                                                  │
│  • Identificador: x, y, z                                       │
│  • Operador: :=, +                                              │
│  • Número: 5, 10                                                │
│  • Palabra clave: TRANSMITIR                                    │
│  • Símbolos: (, ), ;                                            │
└─────────────────────────────────────────────────────────────────┘
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│  FASE 2: ANÁLISIS SINTÁCTICO (Parser)                           │
│  ¿Está bien estructurado?                                       │
│                                                                  │
│  Genera: ÁRBOL DE SINTAXIS ABSTRACTA (AST)                      │
│                                                                  │
│  Programa                                                        │
│  ├─ Asignación[x := 5]                                          │
│  ├─ Asignación[y := 10]                                         │
│  ├─ Asignación[z := x + y]                                      │
│  └─ Transmitir[z]                                               │
└─────────────────────────────────────────────────────────────────┘
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│  FASE 3: ANÁLISIS SEMÁNTICO (Semantic Analyzer)                │
│  ¿Tiene sentido lógico?                                         │
│                                                                  │
│  Valida:                                                         │
│  • x está definida antes de usar ✓                              │
│  • y está definida antes de usar ✓                              │
│  • int + int = int ✓                                            │
│  • Transmitir(int) es válido ✓                                  │
│                                                                  │
│  Genera: TABLA DE SÍMBOLOS                                      │
│  x (int, inicializado)                                          │
│  y (int, inicializado)                                          │
│  z (int, inicializado)                                          │
└─────────────────────────────────────────────────────────────────┘
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│  FASE 4: EJECUCIÓN (Interpreter)                                │
│  ¿Cómo corro esto?                                              │
│                                                                  │
│  Memoria:                           Ejecución:                   │
│  x = 5          ────▶              z := 5 + 10                   │
│  y = 10                            z = 15                        │
│  z = ?                             TRANSMITIR(15)               │
│                                    Salida: 15                    │
└─────────────────────────────────────────────────────────────────┘
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                    SALIDA: Resultado (15)                        │
└─────────────────────────────────────────────────────────────────┘
```

### Componentes del Sistema

```
                    INTER_LEXER
                        │
        ┌───────────────┼───────────────┐
        │               │               │
    ┌───▼───┐       ┌───▼───┐       ┌──▼──┐
    │FRONT  │       │MIDDLE │       │BACK │
    │ END   │       │ END   │       │ END │
    └───┬───┘       └───┬───┘       └──┬──┘
        │               │               │
    ┌───▼──────┐  ┌────▼─────┐   ┌────▼─────┐
    │  Lexer   │  │  Parser  │   │Interpreter│
    │  Tokens  │  │   AST    │   │ Execution │
    └──────────┘  └──────────┘   └───────────┘
```

---

## 🔤 Fase 1: Análisis Léxico (5 min)

### Concepto

El **lexer** es como un **escáner de códigos de barras** en una tienda.

```
┌──────────────────────────────────────┐
│  Entrada: Código caracteres por carácter                │
│                                      │
│  x := 5 + 10;                         │
│  ▼                                   │
│  Caracter: x      → Identificador   │
│  Caracter: :      →   (esperar)     │
│  Caracter: =      → Operador := ✓   │
│  Caracter: 5      → Número 5        │
│  Caracter: +      → Operador +      │
│  Caracter: 1      → Número 1        │
│  Caracter: 0      → Número 10       │
│  Caracter: ;      → Símbolo ;       │
│                                      │
│  Salida: TOKENS (lista de elementos reconocidos)       │
└──────────────────────────────────────┘
```

### Algoritmo: "Maximal Munch"

Intenta reconocer la **secuencia más larga** posible:

```
Ejemplo 1: ":="
┌────────────┐
│ Caracter: : │  ¿Es un token válido? No, sigue...
│ Siguiente =  │  ¿Es := válido? Sí! ✓
└────────────┘

Ejemplo 2: "1variable"
┌────────────┐
│ Caracter: 1 │  ¿Es un número? Sí, pero sigue...
│ Siguiente v │  ¿Es 1v válido? No. Finalizar token [1]
│             │  Nueva lectura: variable ✓
└────────────┘
```

### Validaciones del Lexer

Cada token se valida contra reglas específicas:

```
IDENTIFICADOR
├─ Patrón: [A-Za-z][A-Za-z0-9]*
├─ Máximo 10 caracteres
└─ Error si: variableMuyLargaX  ────▶ E001

NÚMERO
├─ Patrón: [0-9]+
├─ Rango: 0-100
└─ Error si: 150  ────▶ E003

CADENA
├─ Delimitada por "
├─ Debe cerrarse
└─ Error si: "sin cierre  ────▶ E004

SÍMBOLO
├─ Lista permitida: + - * / := > < >= <= = <> .. ( ) { } [ ] , ;
└─ Error si: @  ────▶ E005
```

### Tabla de Símbolos

Registra cada token **único** encontrado:

```
Código: x := 5; y := 10;

                          Tabla de Símbolos
                    ┌─────────────────────────────┐
                    │ ID │ Lexema │ Tipo          │
                    ├─────────────────────────────┤
                    │ 0  │ x      │ Identificador │
                    │ 2  │ :=     │ Operador      │
                    │ 4  │ 5      │ Número        │
                    │ 6  │ ;      │ Símbolo       │
                    │ 8  │ y      │ Identificador │
                    │ 10 │ 10     │ Número        │
                    └─────────────────────────────┘

Salida: Lista de TOKENS (9 tokens encontrados)
```

---

## 🌳 Fase 2: Análisis Sintáctico (5 min)

### Concepto

El **parser** verifica que la **estructura gramatical** sea correcta.

```
Analogía: Análisis léxico es reconocer palabras.
          Análisis sintáctico es reconocer oraciones válidas.

Ejemplo:
"gato rojo" → Válido (sustantivo + adjetivo)
"rojo gato" → Válido también en inglés (pero no en español)
"rojo 123"  → Inválido (adjetivo + número)
```

### Gramática BNF Simplificada

Define qué combinaciones son válidas:

```
<programa> ::= <sentencia> | <programa> <sentencia>

<sentencia> ::= <asignación> | <condicional> | <ciclo>

<asignación> ::= <identificador> ":=" <expresion> ";"

<expresion> ::= <numero>
              | <identificador>
              | <expresion> "+" <expresion>
              | <expresion> "*" <expresion>
              | ...

<condicional> ::= PUERTA "(" <expresion> ")" 
                    <bloque> 
                    [CAMINO <bloque>] 
                  AGUJERO
```

### Construcción del AST

El parser transforma tokens en un **árbol de estructura**:

```
Tokens de entrada:
[x] [:=] [5] [;] [y] [:=] [10] [;] [z] [:=] [x] [+] [y] [;]

                    Construcción del AST
                            │
                         Programa
                       ┌────┼────┐
                       │    │    │
                   Asign Asign Asign
                   (x:=5) (y:=) (z:=)
                            10   /\
                                /  \
                               x    +
                                   / \
                                  x   y
```

### Precedencia de Operadores

Define el **orden correcto** de evaluación:

```
Expresión: 2 + 3 * 4

Precedencia INCORRECTA (izquierda a derecha):
(2 + 3) * 4 = 5 * 4 = 20  ❌

Precedencia CORRECTA (* antes que +):
2 + (3 * 4) = 2 + 12 = 14  ✓

Árbol de Precedencia:
        +
       / \
      2   *
         / \
        3   4
```

### Errores Sintácticos Comunes

```
PUERTA (x > 5
  TRANSMITIR (x)
AGUJERO
     ▲
     └─ Falta cerrar paréntesis
     Error S001: Token faltante
```

---

## 🔍 Fase 3: Análisis Semántico (4 min)

### Concepto

Verifica que el código **tenga sentido lógico**, no solo que sea gramaticalmente correcto.

```
Analogía:
"El gato volador corre rápidamente"
├─ Gramática: ✓ Correcta
└─ Semántica: ❌ Los gatos no vuelan

"x := 5; TRANSMITIR (z);"
├─ Sintaxis: ✓ Correcta
└─ Semántica: ❌ z no está definida
```

### Type Checking (Verificación de Tipos)

Valida que **los tipos sean compatibles** en operaciones:

```
x := 5;           // x es de tipo int
y := 10;          // y es de tipo int
z := x + y;       // int + int = int ✓

a := "hola";      // a es de tipo string
b := a + 5;       // string + int = ? ❌ Error
```

### Tabla de Símbolos Semántica

Registra información sobre **cada variable**:

```
┌────────────────────────────────────────────────────┐
│  Variable │ Tipo  │ Inicializado │ Scope          │
├────────────────────────────────────────────────────┤
│  x        │ int   │ ✓ Sí         │ Global         │
│  y        │ int   │ ✓ Sí         │ Global         │
│  z        │ int   │ ✓ Sí         │ Global         │
│  suma     │ int   │ ✗ No         │ Global         │
└────────────────────────────────────────────────────┘
```

### Validaciones Semánticas

```
1. ¿Todas las variables están definidas antes de usar?
   TRANSMITIR (x)  ← x debe estar declarada

2. ¿Los tipos son compatibles?
   resultado := 5 + 10      ← int + int ✓
   resultado := 5 + "texto" ← int + string ❌

3. ¿Las funciones existen?
   z := calcular(5)  ← función calcular debe existir

4. ¿Los operadores se usan correctamente?
   x > 5      ← correcto (comparación)
   x > y > z  ← incorrecto (demasiados operadores)
```

### Gestión de Scopes

Maneja **contextos anidados** (local vs global):

```
GLOBAL SCOPE
├─ x = 5
├─ función factorial(n)
│  └─ LOCAL SCOPE
│     ├─ parámetro n
│     ├─ resultado = n * factorial(n-1)
│     └─ VOLVER(resultado)
└─ z = factorial(5)

En el scope local, puedo ver x (global) y n (local)
En el scope global, solo veo x y z, no resultado
```

---

## ⚙️ Fase 4: Ejecución (3 min)

### Concepto

El **intérprete** **ejecuta** el programa validado y genera resultados.

```
entrada: AST válido
    │
    ▼
Evalúa nodo a nodo
    │
    ├─ Asignación: guarda valor en memoria
    ├─ Operación: calcula resultado
    ├─ Condicional: elige rama según condición
    ├─ Ciclo: repite bloque
    └─ Print: envía a salida
    │
    ▼
salida: resultados impresos
```

### Memoria Virtual

El intérprete mantiene una **tabla de valores en memoria**:

```
Código: x := 5; y := 10; z := x + y; TRANSMITIR (z);

Ejecución paso a paso:

Paso 1: x := 5
Memoria: {x: 5}

Paso 2: y := 10
Memoria: {x: 5, y: 10}

Paso 3: z := x + y
        Evalúa: x (5) + y (10) = 15
Memoria: {x: 5, y: 10, z: 15}

Paso 4: TRANSMITIR (z)
        Lee memoria: z = 15
Salida: 15
```

### Ejecución de Condicionales

```
Código:
PUERTA (x > 5)
  TRANSMITIR "mayor"
CAMINO
  TRANSMITIR "menor"
AGUJERO

Ejecución (x = 10):
1. Evalúa condición: 10 > 5 = verdadero
2. Ejecuta bloque THEN
3. Salida: "mayor"
```

### Ejecución de Ciclos

```
Código:
RUTA i := 1 .. 3
  TRANSMITIR (i)
AGUJERO

Ejecución:
Iteración 1: i = 1 → Salida: 1
Iteración 2: i = 2 → Salida: 2
Iteración 3: i = 3 → Salida: 3

Salida completa: 1 2 3
```

---

## 🎯 Ejemplo Completo en Acción (4 min)

### Código Original

```
# Factorial de 5
MISION factorial (n)
  PUERTA (n <= 1)
    VOLVER (1)
  CAMINO
    resultado := n * factorial (n - 1);
    VOLVER (resultado)
  AGUJERO
AGUJERO

numero := 5;
respuesta := factorial (numero);
TRANSMITIR (respuesta);
```

### Fase 1: Análisis Léxico

```
Entrada carácter a carácter

MISION ──▶ Palabra clave
factorial ──▶ Identificador
( ──▶ Símbolo
n ──▶ Identificador
) ──▶ Símbolo
...
5 ──▶ Número
;  ──▶ Símbolo

Salida: 30+ Tokens identificados
```

### Fase 2: Análisis Sintáctico

```
Construcción del árbol:

Programa
├─ FunctionDeclaration[factorial]
│  ├─ Parameter: n
│  └─ Body:
│     └─ IfStatement
│        ├─ Condition: n <= 1
│        ├─ ThenBlock: Return(1)
│        └─ ElseBlock: Return(n * factorial(n-1))
└─ Statement:
   ├─ Asignación[numero := 5]
   ├─ Asignación[respuesta := factorial(numero)]
   └─ PrintStatement(respuesta)
```

### Fase 3: Análisis Semántico

```
Validaciones:
✓ factorial está definida antes de usarse
✓ n es parámetro del scope local
✓ resultado es variable local
✓ numero y respuesta están en scope global
✓ int <= int = bool (tipo correcto para PUERTA)
✓ int * int = int (compatible con asignación)
✓ Transmitir(int) es válido

Tabla de Símbolos:
GLOBAL:
  factorial (función)
  numero (int, inicializado)
  respuesta (int, inicializado)

LOCAL (en factorial):
  n (parámetro int)
  resultado (int)
```

### Fase 4: Ejecución

```
Trace de ejecución:

1. numero := 5
   Memoria: {numero: 5}

2. respuesta := factorial(5)
   Llamada: factorial(5)
   
   3.1. ¿5 <= 1? No, rama else
   3.2. resultado := 5 * factorial(4)
        Llamada recursiva: factorial(4)
        
        4.1. ¿4 <= 1? No
        4.2. resultado := 4 * factorial(3)
             Llamada: factorial(3)
             ...
             Llamada: factorial(1)
             ¿1 <= 1? Sí → Retorna 1
             
        4.3. resultado := 4 * 1 = 4
        4.4. Retorna 4
   
   3.3. resultado := 5 * 4 = 20
   3.4. resultado := 20 * 6 = 120
   3.5. Retorna 120
   
   respuesta = 120
   Memoria: {numero: 5, respuesta: 120}

3. TRANSMITIR (respuesta)
   Salida: 120
```

### Visualización en Tiempo Real

```
┌─────────────────────────────────────────┐
│         ENTRADA: Código                  │
│                                         │
│  MISION factorial (n)                   │
│    PUERTA (n <= 1)                      │
│      VOLVER (1)                         │
│    CAMINO                               │
│      resultado := n * factorial(n - 1)  │
│      VOLVER (resultado)                 │
│    AGUJERO                              │
│  AGUJERO                                │
│  numero := 5                            │
│  respuesta := factorial(numero)         │
│  TRANSMITIR (respuesta)                 │
└─────────────────────────────────────────┘
           ▼▼▼▼▼▼▼▼▼▼
┌─────────────────────────────────────────┐
│  FASE 1: Tokens identificados           │
│  ✓ 35 tokens                            │
│  ✓ 0 errores léxicos                    │
└─────────────────────────────────────────┘
           ▼▼▼▼▼▼▼▼▼▼
┌─────────────────────────────────────────┐
│  FASE 2: AST construido                 │
│  ✓ 1 función                            │
│  ✓ 1 condicional anidado                │
│  ✓ 3 asignaciones                       │
│  ✓ 0 errores sintácticos                │
└─────────────────────────────────────────┘
           ▼▼▼▼▼▼▼▼▼▼
┌─────────────────────────────────────────┐
│  FASE 3: Validaciones semánticas        │
│  ✓ Todas las variables definidas        │
│  ✓ Tipos compatibles                    │
│  ✓ Función definida antes de usar       │
│  ✓ 0 errores semánticos                 │
└─────────────────────────────────────────┘
           ▼▼▼▼▼▼▼▼▼▼
┌─────────────────────────────────────────┐
│  FASE 4: Ejecución                      │
│  numero := 5                            │
│  respuesta := factorial(5) = 120        │
│  TRANSMITIR(120)                        │
│                                         │
│  ✓ SALIDA: 120                          │
└─────────────────────────────────────────┘
```

---

## 📊 Resumen de Componentes

### Archivos del Proyecto

```
src/
├── lexer.py           → Fase 1 (tokenización)
├── tokens.py          → Definiciones de tokens
├── parser.py          → Fase 2 (análisis sintáctico)
├── ast_nodes.py       → Definiciones de nodos AST
├── semantic_analyzer.py → Fase 3 (validación)
├── symbol_table.py    → Tabla de símbolos
├── interpreter.py     → Fase 4 (ejecución)
└── errors.py          → Manejo de errores

inter_lexer.py        → Orquestador de fases
```

### Flujo de Control Interno

```
inter_lexer.py (main)
│
├─▶ Lexer.tokenize()
│   └─▶ Genera tokens
│       └─▶ ErrorTable (E001-E006)
│
├─▶ Parser.parse()
│   └─▶ Genera AST
│       └─▶ ErrorTable (S001-S003)
│
├─▶ SemanticAnalyzer.analyze()
│   └─▶ Valida tipos y scopes
│       └─▶ ErrorTable (Sem001-Sem004)
│
├─▶ Interpreter.execute()
│   └─▶ Ejecuta y retorna output
│
└─▶ Imprime resumen y resultados
```

---

## 💡 Insights Clave

### 1. Separación de Responsabilidades

Cada fase hace **exactamente una cosa**:
- Lexer: Reconoce símbolos
- Parser: Verifica estructura
- Semantic Analyzer: Valida lógica
- Interpreter: Ejecuta

### 2. Errores Tempranos = Mejor Debugging

Encontrar errores en cada fase ayuda a:
- Identificar exactamente dónde está el problema
- Evitar pasos innecesarios
- Dar mensajes claros al usuario

### 3. AST es la Piedra Angular

El **Árbol de Sintaxis Abstracta** es:
- Puente entre parser e intérprete
- Usado para análisis semántico
- Base para optimizaciones futuras

### 4. Recursión Descendent para Parsing

El parser usa **funciones recursivas** que reflejan la gramática:

```python
def parse_expression(self):
    return self.parse_logical_or()

def parse_logical_or(self):
    left = self.parse_logical_and()
    while self.match("||"):
        right = self.parse_logical_and()
        left = BinaryOp("||", left, right)
    return left
```

---

## 🎓 Conclusión

Inter_Lexer demuestra que un compilador funcional es un sistema **modular y elegante** donde cada componente juega un papel específico.

**Las 4 fases son la base de TODO compilador:**
- Python → CPython (4 fases)
- Java → JVM (4 fases)
- C → GCC (4 fases)

Entender Inter_Lexer te da **fundamentos que aplican a lenguajes reales**.

---

**Documento de explicación completado**  
**Apto para video educativo de 25 minutos**  
**Incluye analogías, visuales conceptuales y ejemplos paso a paso**
