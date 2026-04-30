<<<<<<< HEAD
# Inter_Lexer - Compilador Léxico

Compilador léxico inspirado en conceptos de la película **Interstellar**, implementado en Python.

## 📋 Requisitos

- Python 3.8+
- Ninguna dependencia externa (solo librerías estándar)

## 🚀 Uso

```bash
python3 inter_lexer.py
```

El programa solicitará código línea por línea. Ingrese su código y presione **Ctrl+D** (macOS/Linux) o **Ctrl+Z** (Windows) para finalizar y analizar.

### Ejemplo de Entrada

```
PUERTA x > 50
  TRANSMITIR x
CAMINO
  TRANSMITIR 0
AGUJERO
```

### Salida

El programa genera 4 pasos:

1. **Paso 1: Tokens** - Lista de elementos identificados
2. **Paso 2: Tabla de Símbolos** - Elementos únicos con IDs pares
3. **Paso 3: Código Reemplazado por IDs** - Representación en números
4. **Paso 4: Tabla de Errores** - Errores encontrados (si hay)

## 🔤 15 Palabras Reservadas

| Categoría | Palabras |
|-----------|----------|
| Condicionales | `PUERTA` (if), `CAMINO` (else) |
| Ciclos | `ORBITA` (while), `RUTA` (for) |
| Funciones | `MISION` (function), `VOLVER` (return), `AGUJERO` (end) |
| Variables | `NAVE` (var), `TRANSMITIR` (print), `SEÑAL` (input) |
| Estructuras | `DIMENSION` (class), `ESTACION` (module) |
| Control | `HORIZONTE` (break), `CUANTICO` (switch), `INFINITO` (while_true) |

## ✅ Validaciones

- **Identificadores:** máximo 10 caracteres, deben empezar con letra
- **Números:** rango 0-100
- **Cadenas:** entre comillas dobles, deben estar cerradas
- **Operadores:** `+`, `-`, `*`, `/`, `:=`
- **Símbolos:** `()`, `{}`, `[]`, `,`, `;`, `>=`, `<=`, `<>`, `..`, etc.

## 📁 Estructura

```
src/
  ├── __init__.py      # Paquete Python
  ├── tokens.py        # Definiciones de tokens
  ├── errors.py        # Manejo de errores
  └── lexer.py         # Analizador léxico principal

inter_lexer.py               # Programa principal
```

## 🔍 Ejemplo Completo

**Entrada:**
```
NAVE x := 75
PUERTA x > 50
  TRANSMITIR x
AGUJERO
```

**Salida Paso 1 (Tokens):**
```
Palabra reservada NAVE
Identificador x
Operador :=
Número entero 75
...
```

**Salida Paso 2 (Tabla de Símbolos):**
```
ID     Lexema               Tipo
0      NAVE                 Palabra Reservada
2      x                    Identificador
4      :=                   Operador
...
```

## 📚 Documentación

- `contexto.md` - Contexto técnico completo
- `ESPECIFICACION.md` - Especificación detallada
- `PALABRAS_RESERVADAS.md` - Lista de palabras con descripciones

## 👤 Autor

Ulises Pineda Enríquez - Proyecto de Compiladores, 7mo Semestre

---

**Versión:** 1.0  
**Estado:** Analizador Léxico Completado ✅
=======

>>>>>>> ab35e780739cf96476bf67eb7db72fe6cc4c2450
