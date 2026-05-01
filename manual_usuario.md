# Manual de Usuario - Inter_Lexer

**Proyecto:** Inter_Lexer - Compilador Inspirado en Interstellar  
**Versión:** 1.0  
**Última Actualización:** Mayo de 2026

---

## 📋 Tabla de Contenidos

1. [Introducción](#introducción)
2. [Instalación y Configuración](#instalación-y-configuración)
3. [Primer Programa](#primer-programa)
4. [Cómo Escribir Programas](#cómo-escribir-programas)
5. [Cómo Ejecutar el Compilador](#cómo-ejecutar-el-compilador)
6. [Ejemplos de Uso](#ejemplos-de-uso)
7. [Referencia de Operaciones](#referencia-de-operaciones)
8. [Solución de Problemas](#solución-de-problemas)

---

## Introducción

**Inter_Lexer** es un compilador educativo que ejecuta programas escritos en un lenguaje personalizado. El lenguaje utiliza **18 palabras clave temáticas** inspiradas en la película *Interstellar*.

### ¿Qué puedo hacer con Inter_Lexer?

- ✅ Escribir programas con operaciones aritméticas
- ✅ Usar condicionales (IF/ELSE)
- ✅ Crear ciclos (FOR, WHILE)
- ✅ Definir funciones
- ✅ Leer entrada y mostrar salida
- ✅ Ver análisis detallado del código

### Requisitos

- Python 3.8 o superior
- Terminal/Consola (bash, zsh, cmd, PowerShell)
- Editor de texto (VS Code, Sublime, etc.)

---

## Instalación y Configuración

### Paso 1: Descargar el Proyecto

```bash
git clone https://github.com/usuario/inter_lexer.git
cd inter_lexer
```

### Paso 2: Crear Entorno Virtual (Opcional pero Recomendado)

```bash
# macOS / Linux
python3 -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
venv\Scripts\activate
```

### Paso 3: Verificar Instalación

```bash
python3 inter_lexer.py
```

Si ves el mensaje `Ingrese código`, ¡está listo!

---

## Primer Programa

### El Clásico "Hola Mundo"

```
TRANSMITIR "Hola mundo"
```

### Cómo ejecutarlo:

```bash
python3 inter_lexer.py
```

Luego escribe:
```
TRANSMITIR "Hola mundo"
```

Presiona **Ctrl+D** (macOS/Linux) o **Ctrl+Z** (Windows) para ejecutar.

**Salida esperada:**
```
Hola mundo
```

---

## Cómo Escribir Programas

### 1. Variables y Asignación

Las variables se crean automáticamente en la primera asignación:

```
x := 5;
nombre := 10;
total := x + nombre;
```

**Reglas:**
- Nombres: máximo 10 caracteres, empiezan con letra
- Números: 0-100
- Usa `:=` para asignar
- Termina con `;`

### 2. Operaciones Aritméticas

```
suma := 5 + 3;          # 8
resta := 10 - 4;         # 6
multiplicacion := 3 * 7;  # 21
division := 100 / 4;      # 25
```

**Orden de operaciones:**
```
* y / antes de + y -
Ejemplo: 2 + 3 * 4 = 14 (no 20)
```

### 3. Comparaciones

```
x := 50;
PUERTA (x > 30)
  TRANSMITIR "Mayor que 30"
AGUJERO
```

**Operadores:** `>`, `<`, `>=`, `<=`, `=`, `<>`

### 4. Condicionales (IF/ELSE)

```
edad := 18;
PUERTA (edad >= 18)
  TRANSMITIR "Mayor de edad"
CAMINO
  TRANSMITIR "Menor de edad"
AGUJERO
```

**Palabras clave:**
- `PUERTA` = if
- `CAMINO` = else
- `AGUJERO` = end

### 5. Lógica Booleana

```
a := 5;
b := 10;

# AND lógico (ambas condiciones deben ser verdaderas)
PUERTA (a > 0 && b > 0)
  TRANSMITIR "Ambos positivos"
AGUJERO

# OR lógico (al menos una debe ser verdadera)
PUERTA (a > 10 || b > 10)
  TRANSMITIR "Al menos uno es mayor que 10"
AGUJERO
```

### 6. Ciclos WHILE

```
contador := 0;
ORBITA (contador < 5)
  TRANSMITIR (contador)
  contador := contador + 1
AGUJERO
```

**Salida:** `0 1 2 3 4`

### 7. Ciclos FOR

```
RUTA i := 1 .. 5
  TRANSMITIR (i)
AGUJERO
```

**Salida:** `1 2 3 4 5`

### 8. Funciones

```
MISION calcularDoble (numero)
  resultado := numero * 2
  VOLVER (resultado)
AGUJERO

valor := calcularDoble (5);
TRANSMITIR (valor);  # Imprime: 10
```

**Palabras clave:**
- `MISION` = function
- `VOLVER` = return
- `AGUJERO` = end

### 9. Entrada y Salida

```
TRANSMITIR "¿Cuál es tu edad?"
edad := SEÑAL
PUERTA (edad >= 18)
  TRANSMITIR "Mayor de edad"
CAMINO
  TRANSMITIR "Menor de edad"
AGUJERO
```

**Palabras clave:**
- `TRANSMITIR` = print
- `SEÑAL` = input

### 10. Comentarios

```
# Esto es un comentario
x := 5;  # También puedes comentar al final de línea
# Los comentarios son ignorados por el compilador
```

---

## Cómo Ejecutar el Compilador

### Opción 1: Modo Interactivo (Recomendado para Aprender)

```bash
python3 inter_lexer.py
```

Escribe el código línea por línea. Cuando termines, presiona:
- **macOS/Linux:** Ctrl+D
- **Windows:** Ctrl+Z + Enter

### Opción 2: Desde un Archivo

Crea `programa.il`:
```
x := 10;
y := 20;
suma := x + y;
TRANSMITIR (suma);
```

Ejecuta:
```bash
echo "x := 10; y := 20; suma := x + y; TRANSMITIR (suma);" | python3 inter_lexer.py
```

### Opción 3: En Python (Para Desarrolladores)

```python
from src.lexer import Lexer
from src.parser import Parser
from src.semantic_analyzer import SemanticAnalyzer
from src.interpreter import Interpreter

# Código fuente
codigo = """
x := 5;
TRANSMITIR (x);
"""

# Análisis
lexer = Lexer(codigo)
lexer.tokenize()

parser = Parser([t for t in lexer.tokens if t.type.name != "ERROR"])
ast = parser.parse()

semantic = SemanticAnalyzer()
semantic.analyze(ast)

# Ejecución
interpreter = Interpreter()
outputs = interpreter.execute(ast)

for output in outputs:
    print(output)
```

---

## Ejemplos de Uso

### Ejemplo 1: Operaciones Aritméticas

```
# Calcular el promedio de 3 números
n1 := 85;
n2 := 90;
n3 := 78;
promedio := (n1 + n2 + n3) / 3;
TRANSMITIR (promedio);
```

**Salida:** `84` (aprox.)

### Ejemplo 2: Conversión de Temperatura

```
celsius := 25;
fahrenheit := (celsius * 9 / 5) + 32;
TRANSMITIR celsius;
TRANSMITIR fahrenheit;
```

**Salida:**
```
25
77
```

### Ejemplo 3: Validación de Edad

```
TRANSMITIR "Ingrese su edad:";
edad := SEÑAL;

PUERTA (edad >= 18)
  TRANSMITIR "Eres mayor de edad"
CAMINO
  TRANSMITIR "Eres menor de edad"
AGUJERO
```

### Ejemplo 4: Tabla de Multiplicar

```
numero := 5;
RUTA i := 1 .. 10
  resultado := numero * i;
  TRANSMITIR (resultado)
AGUJERO
```

**Salida:** `5 10 15 20 25 30 35 40 45 50`

### Ejemplo 5: Suma de Números 1 al 100

```
suma := 0;
RUTA i := 1 .. 100
  suma := suma + i
AGUJERO
TRANSMITIR (suma);
```

**Salida:** `5050`

### Ejemplo 6: Número Factorial

```
MISION factorial (n)
  PUERTA (n <= 1)
    VOLVER (1)
  CAMINO
    resultado := n * factorial (n - 1);
    VOLVER (resultado)
  AGUJERO
AGUJERO

numero := 5;
resultado := factorial (numero);
TRANSMITIR (resultado);
```

**Salida:** `120`

### Ejemplo 7: Adivina el Número

```
secreto := 42;
intentos := 0;

ORBITA (intentos < 3)
  TRANSMITIR "Adivina el número (0-100):";
  intento := SEÑAL;
  intentos := intentos + 1;
  
  PUERTA (intento = secreto)
    TRANSMITIR "¡Acertaste!";
    HORIZONTE
  CAMINO
    PUERTA (intento > secreto)
      TRANSMITIR "Muy alto"
    CAMINO
      TRANSMITIR "Muy bajo"
    AGUJERO
  AGUJERO
AGUJERO
```

---

## Referencia de Operaciones

### 18 Palabras Reservadas

| Tema | Palabra | Significado | Equivalencia |
|------|---------|-------------|--------------|
| Condicional | PUERTA | if | `if (condición) { ... }` |
| Condicional | CAMINO | else | `else { ... }` |
| Ciclo | ORBITA | while | `while (condición) { ... }` |
| Ciclo | RUTA | for | `for (init; cond; update) { ... }` |
| Función | MISION | function | `function nombre() { ... }` |
| Función | VOLVER | return | `return valor;` |
| Función | AGUJERO | end | Cierra bloque |
| Variable | NAVE | var | Declarar variable |
| E/S | TRANSMITIR | print | Mostrar en pantalla |
| E/S | SEÑAL | input | Leer desde teclado |
| **Tipo** | **TIEMPO** | **int** | **Tipo entero** |
| **Tipo** | **VERDAD** | **boolean** | **Tipo booleano** |
| **Tipo** | **MENSAJE** | **string** | **Tipo cadena** |
| Estructura | DIMENSION | class | Clase/estructura |
| Estructura | ESTACION | module | Módulo |
| Control | HORIZONTE | break | Salir de bucle |
| Control | CUANTICO | switch | Cambio condicional |
| Control | INFINITO | while(true) | Bucle infinito |

### Operadores Aritméticos

```
+   Suma
-   Resta
*   Multiplicación
/   División
:=  Asignación
```

### Operadores de Comparación

```
>   Mayor que
<   Menor que
>=  Mayor o igual
<=  Menor o igual
=   Igual
<>  Diferente
..  Rango (para loops)
```

### Operadores Lógicos

```
&&  AND (Y)
||  OR (O)
!   NOT (NO)
```

---

## Solución de Problemas

### Error: "Identificador demasiado largo"

**Problema:** Escribiste un nombre con más de 10 caracteres
```
NAVE variableMuyLargaXXX := 50  # ❌ Error
```

**Solución:** Acorta el nombre
```
NAVE varLarga := 50  # ✅ Correcto
```

### Error: "Número fuera de rango"

**Problema:** Usaste un número > 100
```
NAVE x := 150  # ❌ Error
```

**Solución:** Usa números entre 0 y 100
```
NAVE x := 50  # ✅ Correcto
```

### Error: "Cadena sin comilla de cierre"

**Problema:** Olvidaste cerrar una cadena
```
TRANSMITIR "Hola  # ❌ Error
```

**Solución:** Cierra con comilla
```
TRANSMITIR "Hola"  # ✅ Correcto
```

### Error: "Variable no definida"

**Problema:** Usaste una variable que no existe
```
TRANSMITIR (x)  # ❌ x no está definida
```

**Solución:** Define antes de usar
```
x := 5;
TRANSMITIR (x)  # ✅ Correcto
```

### Error: "Token inesperado"

**Problema:** Sintaxis incorrecta
```
PUERTA (x > 5    # ❌ Falta cerrar paréntesis
  TRANSMITIR (x)
AGUJERO
```

**Solución:** Revisa la sintaxis
```
PUERTA (x > 5)   # ✅ Correcto
  TRANSMITIR (x)
AGUJERO
```

### Error: "Símbolo desconocido"

**Problema:** Usaste un carácter inválido
```
valor @ 50  # ❌ @ no es válido
```

**Solución:** Usa operadores válidos
```
valor := 50  # ✅ Correcto
```

---

## Consejos y Buenas Prácticas

### 1. Usa Nombres Descriptivos
```
# ❌ Malo
x := 10;
y := x + 5;

# ✅ Bueno
edad := 10;
edadFutura := edad + 5;
```

### 2. Comenta tu Código
```
# Calcular el doble de un número
MISION doble (n)
  resultado := n * 2
  VOLVER (resultado)
AGUJERO
```

### 3. Prueba Casos Extremos
```
# Probar con 0
MISION esPositivo (n)
  PUERTA (n > 0)
    VOLVER (1)
  CAMINO
    VOLVER (0)
  AGUJERO
AGUJERO
```

### 4. Usa Ciclos Para Repeticiones
```
# En lugar de repetir, usa un ciclo
RUTA i := 1 .. 5
  TRANSMITIR "Hola"
AGUJERO
```

---

## Próximos Pasos

1. **Aprende la Sintaxis:** Practica con los ejemplos
2. **Lee el Documento Técnico:** Para entender cómo funciona internamente
3. **Ve el Video Explicativo:** Para ver Inter_Lexer en acción
4. **Experimenta:** Crea tus propios programas

---

**Manual de usuario completado**  
**Para más detalles técnicos, consulta: documento_tecnico.md**  
**Para entender la lógica del compilador, consulta: explicacion_logica.md**
