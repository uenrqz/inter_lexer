# 15 Palabras Reservadas de Inter_Lexer

## Descripción
Las palabras reservadas de Inter_Lexer están inspiradas en conceptos de la película Interstellar. Todas cumplen con la restricción de máximo 10 caracteres para identificadores.

## Listado Completo

### 🚪 Condicionales (2 palabras)
| Palabra | Caracteres | Equivalencia | Descripción |
|---------|-----------|--------------|-------------|
| `PUERTA` | 6 | `if` | Apertura de posibilidades/decisión |
| `CAMINO` | 6 | `else` | Alternativa/otro camino |

### 🌍 Ciclos (2 palabras)
| Palabra | Caracteres | Equivalencia | Descripción |
|---------|-----------|--------------|-------------|
| `ORBITA` | 6 | `while` | Movimiento repetitivo alrededor |
| `RUTA` | 4 | `for` | Camino predefinido con pasos |

### 🛸 Funciones y Bloques (3 palabras)
| Palabra | Caracteres | Equivalencia | Descripción |
|---------|-----------|--------------|-------------|
| `MISION` | 6 | `function` | Operación importante a realizar |
| `VOLVER` | 6 | `return` | Regreso con resultado |
| `AGUJERO` | 7 | `end` | Finalización/cierre |

### 📡 Variables y Operaciones (3 palabras)
| Palabra | Caracteres | Equivalencia | Descripción |
|---------|-----------|--------------|-------------|
| `NAVE` | 4 | `var` | Contenedor de datos |
| `TRANSMITIR` | 10 | `print` | Enviar información |
| `SEÑAL` | 6 | `input` | Recibir información |

### 🌌 Estructuras de Datos (2 palabras)
| Palabra | Caracteres | Equivalencia | Descripción |
|---------|-----------|--------------|-------------|
| `DIMENSION` | 9 | `class` | Entidades multidimensionales |
| `ESTACION` | 8 | `module` | Bloques independientes |

### ⏱️ Control de Flujo (3 palabras)
| Palabra | Caracteres | Equivalencia | Descripción |
|---------|-----------|--------------|-------------|
| `HORIZONTE` | 9 | `break` | Evento límite/quiebre |
| `CUANTICO` | 8 | `switch` | Cambio de estados cuánticos |
| `INFINITO` | 8 | `while true` | Bucle infinito sin fin |

---

## Total: 15 Palabras Reservadas

**Todos los nombres cumplen con:**
- ✅ Máximo 10 caracteres (validación del lexer)
- ✅ Empiezan con letra (A-Z)
- ✅ Solo contienen letras (A-Z, a-z)
- ✅ Case-sensitive (diferencia mayúsculas/minúsculas)

---

## Ejemplos de Uso

```
PUERTA contador > 10
  TRANSMITIR "Mayor que 10"
CAMINO
  TRANSMITIR "Menor o igual a 10"
AGUJERO

RUTA i := 1 .. 100
  NAVE suma := suma + i
AGUJERO

MISION calcular resultado
  VOLVER resultado * 2
AGUJERO
```

---

## Notas Importantes

1. **Case-Sensitive**: `PUERTA`, `puerta`, `Puerta` son diferentes
2. **Máximo 10 caracteres**: Todas las palabras respetan este límite
3. **Solo en MAYÚSCULAS**: Se recomienda usar siempre mayúsculas para reservadas
4. **No pueden ser identificadores**: No pueden usarse como nombres de variables

---

## Historial de Cambios

**Versión 1.0 (28 de Abril, 2026):**
- Definición inicial de 15 palabras
- Cambio: `TRAYECTORIA` → `RUTA` (11 chars → 4 chars)
- Cambio: `TIEMPORELATIVO` → `INFINITO` (14 chars → 8 chars)
- Todas las palabras cumplen con validaciones del lexer
