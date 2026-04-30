# Guía de Uso - Lexer Inter_Lexer

## 🚀 Inicio Rápido

### Opción 1: Interfaz Interactiva Completa
```bash
cd Inter_Lexer
python3 inter_lexer.py
```

**Menú disponible:**
1. Modo Interactivo - Escribe código línea por línea
2. Cargar Archivo - Analiza un archivo .astro
3. Ejecutar Ejemplos - Pruebas predefinidas
4. Salir

### Opción 2: Consola Interactiva Simplificada
```bash
python3 consola_interactiva.py
```

Ingresa código y presiona Ctrl+D (macOS/Linux) o Ctrl+Z (Windows) para analizar.

### Opción 3: Ejemplos de Prueba
```bash
python3 ejemplos_prueba.py
```

Ejecuta ejemplos predefinidos con análisis completo.

### Opción 4: Pruebas Rápidas
```bash
python3 test_quick.py
```

Ejecuta 8 pruebas rápidas del lexer.

---

## 📖 Ejemplos de Uso

### Desde Python

```python
from src.lexer import Lexer

# Crear lexer con código
codigo = """
PUERTA x > 50
  TRANSMITIR x
CAMINO
  TRANSMITIR 0
AGUJERO
"""

# Analizar
lexer = Lexer(codigo)
lexer.tokenize()

# Ver resultados
lexer.print_full_report()

# Acceder a datos programáticamente
for token in lexer.tokens:
    print(f"Token: {token.lexeme} ({token.type.value})")

for error in lexer.error_table.get_errors():
    print(f"Error: {error.code.value} - {error.message}")
```

### Desde Consola

```bash
$ python3 inter_lexer.py
> NAVE contador := 10
> RUTA i := 1 .. 5
>   TRANSMITIR i
> AGUJERO
> [Ctrl+D]
```

---

## 🔤 Sintaxis Inter_Lexer

### 15 Palabras Reservadas

| Categoría | Palabras |
|-----------|----------|
| Condicionales | PUERTA (if), CAMINO (else) |
| Ciclos | ORBITA (while), RUTA (for) |
| Funciones | MISION (function), VOLVER (return), AGUJERO (end) |
| Variables | NAVE (var), TRANSMITIR (print), SEÑAL (input) |
| Estructuras | DIMENSION (class), ESTACION (module) |
| Control | HORIZONTE (break), CUANTICO (switch), INFINITO (while_true) |

### Operadores

**Aritméticos:**
- `+` suma
- `-` resta
- `*` multiplicación
- `/` división
- `:=` asignación

**Relacionales:**
- `>` mayor que
- `<` menor que
- `>=` mayor o igual
- `<=` menor o igual
- `=` igual
- `<>` diferente
- `..` rango

**Símbolos:**
- `()` paréntesis
- `{}` bloques
- `[]` arreglos
- `,` separador
- `;` fin de sentencia

### Validaciones

- **Identificadores:** máx 10 caracteres, empiezan con letra
- **Números:** 0-100
- **Cadenas:** entre comillas dobles, deben estar cerradas

---

## 📂 Archivos de Prueba

### Archivo de Ejemplo Completo
```astro
MISION calcular
  NAVE resultado := 0
  
  PUERTA x > 100
    resultado := 100
  CAMINO
    resultado := x
  AGUJERO
  
  VOLVER resultado
AGUJERO

RUTA i := 1 .. 10
  TRANSMITIR i
AGUJERO
```

Guardar como: `programa.astro`

Ejecutar:
```bash
python3 inter_lexer.py programa.astro
```

---

## ⚠️ Códigos de Error

| Código | Error | Solución |
|--------|-------|----------|
| E001 | Identificador demasiado largo | Máximo 10 caracteres |
| E002 | Identificador inválido | Empezar con letra |
| E003 | Número fuera de rango | Usar 0-100 |
| E004 | Cadena sin cierre | Cerrar con `"` |
| E005 | Símbolo desconocido | Usar símbolos válidos |
| E006 | Número inválido | Usar solo dígitos |

---

## 📊 Entender la Salida

### TOKENS
Lista de todos los elementos identificados:
```
Palabra reservada PUERTA
Identificador x
Símbolo >
Número entero 50
```

### TABLA DE SÍMBOLOS
Registro de elementos únicos con ID (números pares):
```
ID     LEXEMA           TIPO
0      PUERTA           Palabra Reservada
2      x                Identificador
4      >                Símbolo
6      50               Número
```

### TABLA DE ERRORES
Errores encontrados durante el análisis:
```
E001 - Identificador demasiado largo: variableMuyLargaX
E003 - Número fuera de rango: 150
```

---

## 🎯 Casos de Prueba Recomendados

### Caso 1: Código Válido Simple
```
NAVE x := 50
TRANSMITIR x
```

### Caso 2: Condicional
```
PUERTA x > 100
  TRANSMITIR x
CAMINO
  TRANSMITIR 0
AGUJERO
```

### Caso 3: Ciclo
```
RUTA i := 1 .. 10
  TRANSMITIR i
AGUJERO
```

### Caso 4: Con Errores
```
NAVE variableMuyLargaX := 150
TRANSMITIR "sin cierre
valor @ invalido
```

---

## 🐛 Solución de Problemas

**P: El programa no reconoce mis palabras reservadas**
- R: Las palabras deben estar en MAYÚSCULAS: `PUERTA` no `puerta`

**P: Me marca error en números válidos**
- R: El rango es 0-100 (inclusive). Números mayores a 100 son error.

**P: El identificador es rechazado**
- R: Máximo 10 caracteres y debe empezar con letra (sin números ni símbolos)

**P: Cadena sin cierre error**
- R: Asegúrate de cerrar las cadenas con comillas: `"texto"`

**P: Símbolo desconocido error**
- R: Usa solo los símbolos permitidos: `(){}[]` y `,;`

---

## 📚 Documentación Adicional

- `contexto.md` - Contexto completo del proyecto
- `ESPECIFICACION.md` - Especificación técnica detallada
- `PALABRAS_RESERVADAS.md` - Lista de 15 palabras
- `README.md` - Introducción general
- `src/README.md` - Documentación del módulo Python

---

## 🎓 Características Avanzadas

### Acceso a Tabla de Símbolos
```python
lexer = Lexer("NAVE x := 50")
lexer.tokenize()

# Obtener todos los tokens únicos
for token in lexer.symbol_table.get_all_tokens():
    print(f"ID: {lexer.symbol_table.tokens[token.lexeme][0]}")
    print(f"Lexema: {token.lexeme}")
    print(f"Tipo: {token.type.value}")
```

### Búsqueda por ID
```python
# Buscar token por su ID
token = lexer.symbol_table.get_token_by_id(0)
print(f"Token ID 0: {token.lexeme}")
```

### Análisis de Errores
```python
# Verificar si hay errores
if lexer.error_table.has_errors():
    for error in lexer.error_table.get_errors():
        print(f"{error.code.value}: {error.message}")
```

---

## 📞 Soporte

Para reportar problemas o sugerencias, consulta la documentación en:
- `/ESPECIFICACION.md`
- `/contexto.md`
- `/src/README.md`

---

**Versión:** 1.0  
**Última actualización:** 28 de Abril, 2026  
**Estado:** ✅ Fully Functional
