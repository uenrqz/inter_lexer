# Especificación Técnica - Compilador Inter_Lexer

## Categorías de Tokens

### 1. IDENTIFICADORES
**Patrón**: `^[A-Za-z][A-Za-z0-9]*$`
- Longitud máxima: 10 caracteres
- Primer carácter: obligatoriamente letra (A-Z, a-z)
- Resto: letras o dígitos (0-9)
- Error si excede 10 caracteres: `IdentifierTooLong`

### 2. NÚMEROS ENTEROS
**Patrón**: `^[0-9]+$`
- Rango válido: 0-100 (inclusive)
- Sin signo (solo positivos)
- Error si fuera de rango: `NumberOutOfRange`
- Error si no es secuencia de dígitos: `InvalidNumber`

### 3. CADENAS DE CARACTERES
**Patrón**: Delimitadas por comillas dobles `"`
- Contenido: cualquier carácter excepto comilla no escapada
- Se clasifican por contenido:
  - Solo letras: "Cadena (solo letras)"
  - Letras y números: "Cadena (letras y números)"
  - Otros caracteres: "Cadena"
- Verificar: contiene secuencia "asdfg" → nota especial
- Error si no tiene cierre: `UnterminatedString`

### 4. OPERADORES ARITMÉTICOS
- `+` → Suma
- `-` → Resta
- `*` → Multiplicación
- `/` → División
- `:=` → Asignación

### 5. SÍMBOLOS Y OPERADORES RELACIONALES
#### Relacionales
- `>=` → Mayor o igual
- `<=` → Menor o igual
- `<>` → Diferente
- `..` → Rango
- `>` → Mayor que
- `<` → Menor que
- `=` → Igual

#### Bloques y Agrupación
- `{` / `}` → Bloques
- `[` / `]` → Arreglos
- `(` / `)` → Agrupación

#### Separadores
- `,` → Separador
- `;` → Fin de sentencia

### 6. PALABRAS RESERVADAS (15 TOTAL)

#### Condicionales (2)
| Palabra | Significado |
|---------|-------------|
| `PUERTA` | if |
| `CAMINO` | else |

#### Ciclos (2)
| Palabra | Significado |
|---------|-------------|
| `ORBITA` | while |
| `TRAYECTORIA` | for |

#### Funciones y Bloques (3)
| Palabra | Significado |
|---------|-------------|
| `MISION` | function |
| `VOLVER` | return |
| `AGUJERO` | end |

#### Variables y Operaciones (3)
| Palabra | Significado |
|---------|-------------|
| `NAVE` | var |
| `TRANSMITIR` | print |
| `SEÑAL` | input |

#### Estructuras de Datos (2)
| Palabra | Significado |
|---------|-------------|
| `DIMENSION` | class / struct |
| `ESTACION` | module |

#### Control de Flujo (3)
| Palabra | Significado |
|---------|-------------|
| `HORIZONTE` | break |
| `CUANTICO` | switch |
| `TIEMPORELATIVO` | while true |

---

## Tipos de Error

| Código | Nombre | Descripción |
|--------|--------|-------------|
| E001 | IdentifierTooLong | Identificador excede 10 caracteres |
| E002 | InvalidIdentifier | Identificador no cumple patrón (no empieza con letra) |
| E003 | NumberOutOfRange | Número fuera del rango [0,100] |
| E004 | UnterminatedString | Cadena sin comilla de cierre |
| E005 | UnknownSymbol | Símbolo no reconocido |
| E006 | InvalidNumber | Secuencia de dígitos y letras que no es válida |

---

## Principio de Análisis: Maximal Munch

El lexer funciona carácter a carácter aplicando **maximal munch**:
1. Intenta reconocer la secuencia más larga posible
2. Prioriza operadores multi-carácter (`:=`, `>=`, etc.)
3. Si no puede continuar, finaliza el token actual

**Ejemplos**:
```
Entrada: "1variable"
→ Tokens: [1] (número) + [variable] (identificador)

Entrada: "12a3"
→ Tokens: [12] (número) + [a3] (identificador)

Entrada: ":="
→ Tokens: [:=] (asignación)

Entrada: ":"
→ Tokens: [:] (error: símbolo desconocido)
```

---

## Estructura de Salida

### Impresión de Token Válido
```
Tipo: Palabra Reservada
Lexema: PUERTA
```

### Impresión de Error
```
Error E001 - Identificador demasiado largo (max 10): variableMuyLarga123
```

### Tabla de Errores (al final del análisis)
```
--- Tabla de Errores ---
E001 - Identificador demasiado largo: variableMuyLarga
E003 - Número fuera de rango: 150
E005 - Símbolo desconocido: @
```

---

## Tabla de Símbolos (Tabla de Tokens)

Mantiene registro de cada token único encontrado con:
- ID (número par secuencial: 0, 2, 4, ...)
- Lexema (texto del token)
- Tipo (categoría del token)
- Nota (información adicional si aplica)

---

## Ejemplo Completo de Análisis

**Entrada**:
```
PUERTA x := 50
```

**Tokens**:
```
[PUERTA] [x] [:=] [50]
```

**Tabla de Símbolos**:
| ID | Lexema | Tipo | Nota |
|----|--------|------|------|
| 0 | PUERTA | Palabra Reservada | if |
| 2 | x | Identificador | |
| 4 | := | Operador | Asignación |
| 6 | 50 | Número | Valor: 50 |

**Tabla de Errores**:
```
(ninguno)
```

---

## Requerimientos No Funcionales

- Rendimiento: O(n) donde n es la longitud del código fuente
- Memoria: proporcional al número de tokens únicos
- Precisión: 100% en reconocimiento de patrones definidos
- Mantenibilidad: código modular y bien comentado
