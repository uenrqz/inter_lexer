# Guía Completa de Operaciones en Inter_Lexer

## 🚀 Resumen Ejecutivo

**SÍ, Inter_Lexer soporta completamente todas las operaciones básicas de un lenguaje de programación:**

✅ **Aritméticas** (+, -, *, /)  
✅ **Lógicas** (&&, ||, !)  
✅ **Comparación** (>, <, >=, <=, =, <>)  
✅ **Asignación** (:=)  
✅ **Control de Flujo** (PUERTA/CAMINO, ORBITA, RUTA, INFINITO, HORIZONTE)  
✅ **Funciones** (MISION, VOLVER)  
✅ **Entrada/Salida** (TRANSMITIR, SEÑAL)

---

## 1️⃣ OPERACIONES ARITMÉTICAS

### Operadores Soportados
```
+  Suma
-  Resta
*  Multiplicación
/  División
```

### Precedencia (orden de evaluación)
```
1. * /  (primero)
2. + -  (segundo)

Ejemplo: 2 + 3 * 4 = 2 + 12 = 14 (no 20)
```

### Ejemplos en Inter_Lexer

#### Suma
```inter_lexer
x := 5;
y := 10;
resultado := x + y;
TRANSMITIR (resultado);  # 15
```

#### Resta
```inter_lexer
a := 100;
b := 30;
diferencia := a - b;
TRANSMITIR (diferencia);  # 70
```

#### Multiplicación
```inter_lexer
base := 5;
altura := 8;
area := base * altura;
TRANSMITIR (area);  # 40
```

#### División
```inter_lexer
total := 100;
partes := 4;
porParte := total / partes;
TRANSMITIR (porParte);  # 25
```

#### Operaciones Complejas
```inter_lexer
# Respeta precedencia matemática
x := 2;
y := 3;
z := 4;
resultado := x + y * z;    # 2 + 12 = 14
TRANSMITIR (resultado);
```

---

## 2️⃣ OPERACIONES LÓGICAS

### Operadores Soportados
```
&&  AND lógico (ambas condiciones verdaderas)
||  OR lógico  (al menos una condición verdadera)
!   NOT        (negación)
```

### Tablas de Verdad

#### AND (&&)
```
true  && true  = true
true  && false = false
false && true  = false
false && false = false
```

#### OR (||)
```
true  || true  = true
true  || false = true
false || true  = true
false || false = false
```

#### NOT (!)
```
!true  = false
!false = true
```

### Ejemplos en Inter_Lexer

#### AND Lógico
```inter_lexer
edad := 25;
tieneCarnet := 1;

PUERTA (edad >= 18 && tieneCarnet = 1)
  TRANSMITIR "Puede conducir"
CAMINO
  TRANSMITIR "No puede conducir"
AGUJERO
```

#### OR Lógico
```inter_lexer
esEstudiante := 1;
esEmpleado := 0;

PUERTA (esEstudiante = 1 || esEmpleado = 1)
  TRANSMITIR "Tiene descuento"
CAMINO
  TRANSMITIR "Sin descuento"
AGUJERO
```

#### Condiciones Múltiples
```inter_lexer
temperatura := 25;
humedad := 60;
presion := 1013;

PUERTA (temperatura > 20 && humedad < 70 && presion >= 1010)
  TRANSMITIR "Clima normal"
AGUJERO
```

---

## 3️⃣ OPERACIONES DE COMPARACIÓN

### Operadores Soportados
```
>   Mayor que
<   Menor que
>=  Mayor o igual
<=  Menor o igual
=   Igual
<>  Diferente
..  Rango (en bucles)
```

### Ejemplos en Inter_Lexer

#### Mayor que (>)
```inter_lexer
valor := 50;
PUERTA (valor > 30)
  TRANSMITIR "Mayor que 30"
AGUJERO
```

#### Menor o igual (<=)
```inter_lexer
edad := 17;
PUERTA (edad <= 18)
  TRANSMITIR "Menor de edad"
AGUJERO
```

#### Igualdad (=)
```inter_lexer
contraseña := 1234;
ingreso := 1234;

PUERTA (contraseña = ingreso)
  TRANSMITIR "Acceso permitido"
CAMINO
  TRANSMITIR "Contraseña incorrecta"
AGUJERO
```

#### Desigualdad (<>)
```inter_lexer
estado1 := 5;
estado2 := 10;

PUERTA (estado1 <> estado2)
  TRANSMITIR "Estados diferentes"
AGUJERO
```

#### Rango (..)
```inter_lexer
# Usado en bucles for
RUTA i := 1 .. 100
  TRANSMITIR (i)
AGUJERO
```

---

## 4️⃣ OPERACIÓN DE ASIGNACIÓN

### Operador
```
:=  Asignación (asigna valor a variable)
```

### Ejemplos en Inter_Lexer

#### Asignación Simple
```inter_lexer
x := 5;
nombre := 100;
```

#### Asignación desde Expresión
```inter_lexer
a := 10;
b := 20;
suma := a + b;
TRANSMITIR (suma);  # 30
```

#### Asignación Actualizada
```inter_lexer
contador := 0;
contador := contador + 1;  # contador ahora es 1
contador := contador + 1;  # contador ahora es 2
contador := contador * 2;  # contador ahora es 4
```

---

## 5️⃣ CONTROL DE FLUJO

### 5.1 Condicionales - PUERTA / CAMINO

#### Estructura IF
```inter_lexer
PUERTA (condición)
  # bloque si es verdadero
AGUJERO
```

#### Estructura IF/ELSE
```inter_lexer
PUERTA (condición)
  # bloque si es verdadero
CAMINO
  # bloque si es falso
AGUJERO
```

#### Estructura IF/ELSE IF/ELSE
```inter_lexer
calificacion := 75;

PUERTA (calificacion >= 90)
  TRANSMITIR "Sobresaliente"
CAMINO
  PUERTA (calificacion >= 70)
    TRANSMITIR "Aprobado"
  CAMINO
    PUERTA (calificacion >= 50)
      TRANSMITIR "Regular"
    CAMINO
      TRANSMITIR "Reprobado"
    AGUJERO
  AGUJERO
AGUJERO
```

### 5.2 Bucles - ORBITA (While)

#### Estructura Básica
```inter_lexer
ORBITA (condición)
  # bloque que se repite
AGUJERO
```

#### Ejemplo - Contar hasta 5
```inter_lexer
contador := 0;
ORBITA (contador < 5)
  TRANSMITIR (contador)
  contador := contador + 1
AGUJERO
# Imprime: 0, 1, 2, 3, 4
```

#### Ejemplo - Suma acumulativa
```inter_lexer
suma := 0;
num := 1;
ORBITA (num <= 100)
  suma := suma + num
  num := num + 1
AGUJERO
TRANSMITIR (suma)  # 5050
```

### 5.3 Bucles - RUTA (For)

#### Estructura Básica
```inter_lexer
RUTA i := inicio .. fin
  # bloque que se repite
AGUJERO
```

#### Ejemplo - Imprimir 1 a 10
```inter_lexer
RUTA i := 1 .. 10
  TRANSMITIR (i)
AGUJERO
```

#### Ejemplo - Suma con bucle for
```inter_lexer
suma := 0;
RUTA i := 1 .. 100
  suma := suma + i
AGUJERO
TRANSMITIR (suma)  # 5050
```

### 5.4 Bucles Infinitos - INFINITO

#### Estructura Básica
```inter_lexer
INFINITO
  # bloque que se repite indefinidamente
AGUJERO
```

#### Ejemplo - Con salida
```inter_lexer
contador := 0;
INFINITO
  TRANSMITIR (contador)
  contador := contador + 1
  PUERTA (contador >= 5)
    HORIZONTE  # break
  AGUJERO
AGUJERO
```

### 5.5 Break - HORIZONTE

Detiene la ejecución del bucle actual.

```inter_lexer
ORBITA (1)  # mientras sea verdadero
  SEÑAL (numero)
  PUERTA (numero = 0)
    HORIZONTE  # salir del bucle
  AGUJERO
AGUJERO
```

---

## 6️⃣ FUNCIONES

### Definición - MISION

#### Estructura Básica
```inter_lexer
MISION nombreFuncion (parametro1, parametro2)
  # cuerpo de la función
AGUJERO
```

### Retorno - VOLVER

```inter_lexer
VOLVER (valor)
```

### Ejemplos en Inter_Lexer

#### Función Simple - Cuadrado
```inter_lexer
MISION cuadrado (num)
  resultado := num * num
  VOLVER (resultado)
AGUJERO

# Uso
cuad := cuadrado (5)
TRANSMITIR (cuad)  # 25
```

#### Función - Máximo de dos números
```inter_lexer
MISION maximo (a, b)
  PUERTA (a > b)
    VOLVER (a)
  CAMINO
    VOLVER (b)
  AGUJERO
AGUJERO

max := maximo (10, 20)
TRANSMITIR (max)  # 20
```

#### Función - Factorial (recursiva)
```inter_lexer
MISION factorial (n)
  PUERTA (n <= 1)
    VOLVER (1)
  CAMINO
    resultado := n * factorial (n - 1)
    VOLVER (resultado)
  AGUJERO
AGUJERO

fact := factorial (5)
TRANSMITIR (fact)  # 120
```

#### Función sin Retorno
```inter_lexer
MISION saludar (nombre)
  TRANSMITIR "Hola "
  TRANSMITIR (nombre)
AGUJERO

saludar ("Inter_Lexer")
```

---

## 7️⃣ ENTRADA Y SALIDA

### TRANSMITIR - Salida (Print)
```inter_lexer
TRANSMITIR (variable)
TRANSMITIR (expresion)
```

### SEÑAL - Entrada (Input)
```inter_lexer
variable := SEÑAL
```

### Ejemplos en Inter_Lexer

#### Salida Simple
```inter_lexer
TRANSMITIR (5)
TRANSMITIR (100)
TRANSMITIR "Hola mundo"
```

#### Entrada Simple
```inter_lexer
TRANSMITIR "Ingrese su edad:"
edad := SEÑAL
TRANSMITIR "Su edad es:"
TRANSMITIR (edad)
```

#### Programa Interactivo
```inter_lexer
TRANSMITIR "¿Cuál es su nombre?"
nombre := SEÑAL

TRANSMITIR "¿Cuál es su edad?"
edad := SEÑAL

PUERTA (edad >= 18)
  TRANSMITIR "Bienvenido "
  TRANSMITIR (nombre)
CAMINO
  TRANSMITIR "Debes ser mayor de edad"
AGUJERO
```

---

## 📋 PROGRAMA COMPLETO - EJEMPLO INTEGRAL

### Calculadora Interactiva
```inter_lexer
# PROGRAMA: Calculadora de operaciones básicas

MISION sumar (a, b)
  resultado := a + b
  VOLVER (resultado)
AGUJERO

MISION restar (a, b)
  resultado := a - b
  VOLVER (resultado)
AGUJERO

MISION multiplicar (a, b)
  resultado := a * b
  VOLVER (resultado)
AGUJERO

MISION dividir (a, b)
  resultado := a / b
  VOLVER (resultado)
AGUJERO

# Programa Principal
TRANSMITIR "CALCULADORA INTER_LEXER"
TRANSMITIR "Operación permitidas: 1=Suma, 2=Resta, 3=Mult, 4=Div"

TRANSMITIR "Ingrese operación:"
operacion := SEÑAL

TRANSMITIR "Ingrese primer número:"
num1 := SEÑAL

TRANSMITIR "Ingrese segundo número:"
num2 := SEÑAL

resultado := 0;
PUERTA (operacion = 1)
  resultado := sumar (num1, num2)
CAMINO
  PUERTA (operacion = 2)
    resultado := restar (num1, num2)
  CAMINO
    PUERTA (operacion = 3)
      resultado := multiplicar (num1, num2)
    CAMINO
      PUERTA (operacion = 4)
        resultado := dividir (num1, num2)
      AGUJERO
    AGUJERO
  AGUJERO
AGUJERO

TRANSMITIR "Resultado:"
TRANSMITIR (resultado)
```

---

## 🎯 MATRIZ DE COMPATIBILIDAD

| Operación | Símbolo | Palabras Reservadas | Ejemplo |
|-----------|---------|-------------------|---------|
| Suma | + | - | x := 5 + 3; |
| Resta | - | - | x := 10 - 3; |
| Multiplicación | * | - | x := 5 * 2; |
| División | / | - | x := 10 / 2; |
| AND | && | - | PUERTA (a && b) |
| OR | \|\| | - | PUERTA (a \|\| b) |
| Mayor | > | - | PUERTA (x > 5) |
| Menor | < | - | PUERTA (x < 5) |
| Igual | = | - | PUERTA (x = 5) |
| Diferente | <> | - | PUERTA (x <> 5) |
| Asignación | := | - | x := 5; |
| Condicional | - | PUERTA, CAMINO, AGUJERO | PUERTA (x) AGUJERO |
| While | - | ORBITA, AGUJERO | ORBITA (x < 5) AGUJERO |
| For | - | RUTA, AGUJERO | RUTA i := 1 .. 5 AGUJERO |
| Infinito | - | INFINITO, AGUJERO | INFINITO AGUJERO |
| Break | - | HORIZONTE | HORIZONTE |
| Función | - | MISION, AGUJERO | MISION f() AGUJERO |
| Retorno | - | VOLVER | VOLVER (x) |
| Print | - | TRANSMITIR | TRANSMITIR (x) |
| Input | - | SEÑAL | x := SEÑAL |

---

## ✅ CONCLUSIÓN

Inter_Lexer es un lenguaje **completamente funcional** que soporta:

✅ **Todas las operaciones aritméticas** básicas y complejas  
✅ **Toda la lógica booleana** (AND, OR, NOT)  
✅ **Todas las comparaciones** (mayor, menor, igual, etc.)  
✅ **Asignación de variables**  
✅ **Control de flujo completo** (if/else, while, for, break)  
✅ **Funciones** con parámetros y retorno  
✅ **Entrada/Salida** interactiva  

Todo usando **palabras reservadas temáticas inspiradas en Interstellar** que mantienen el máximo de 10 caracteres.

