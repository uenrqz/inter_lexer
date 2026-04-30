"""
EJEMPLOS DE OPERACIONES CON INTER_LEXER

Este documento muestra ejemplos completos de cómo usar el lenguaje Inter_Lexer
para realizar operaciones aritméticas, lógicas, de comparación, asignación y
control de flujo usando las 15 palabras reservadas temáticas inspiradas en Interstellar.
"""

# ═══════════════════════════════════════════════════════════════════════════
# 1. OPERACIONES ARITMÉTICAS (+, -, *, /)
# ═══════════════════════════════════════════════════════════════════════════

EJEMPLO_1_SUMA = """
# Suma de números
x := 5;
y := 10;
z := x + y;
TRANSMITIR (z);
# Resultado: 15
"""

EJEMPLO_2_RESTA = """
# Resta
a := 100;
b := 30;
c := a - b;
TRANSMITIR (c);
# Resultado: 70
"""

EJEMPLO_3_MULTIPLICACION = """
# Multiplicación
lado1 := 5;
lado2 := 8;
area := lado1 * lado2;
TRANSMITIR (area);
# Resultado: 40
"""

EJEMPLO_4_DIVISION = """
# División
total := 100;
partes := 4;
resultado := total / partes;
TRANSMITIR (resultado);
# Resultado: 25
"""

EJEMPLO_5_OPERACIONES_COMPLEJAS = """
# Operaciones aritméticas combinadas (respeta precedencia)
x := 2;
y := 3;
z := 4;
# Cálculo: 2 + 3 * 4 = 2 + 12 = 14
resultado := x + y * z;
TRANSMITIR (resultado);
"""

# ═══════════════════════════════════════════════════════════════════════════
# 2. OPERACIONES LÓGICAS (&&, ||)
# ═══════════════════════════════════════════════════════════════════════════

EJEMPLO_6_AND_LOGICO = """
# AND lógico - ambas condiciones deben ser verdaderas
x := 5;
y := 10;
PUERTA (x > 0 && y > 0)
  TRANSMITIR "Ambos positivos"
CAMINO
  TRANSMITIR "Alguno no es positivo"
AGUJERO
"""

EJEMPLO_7_OR_LOGICO = """
# OR lógico - al menos una condición debe ser verdadera
edad := 15;
tienePermiso := 0;
PUERTA (edad >= 18 || tienePermiso = 1)
  TRANSMITIR "Puedes entrar"
CAMINO
  TRANSMITIR "No puedes entrar"
AGUJERO
"""

EJEMPLO_8_CONDICIONES_COMPLEJAS = """
# Múltiples condiciones lógicas
temperatura := 25;
humedad := 60;
presion := 1013;

PUERTA (temperatura > 20 && humedad < 70 && presion >= 1010)
  TRANSMITIR "Condiciones normales"
CAMINO
  TRANSMITIR "Condiciones anómalas"
AGUJERO
"""

# ═══════════════════════════════════════════════════════════════════════════
# 3. OPERACIONES DE COMPARACIÓN (>, <, >=, <=, =, <>)
# ═══════════════════════════════════════════════════════════════════════════

EJEMPLO_9_MAYOR_QUE = """
# Mayor que (>)
valor := 50;
PUERTA (valor > 30)
  TRANSMITIR "Es mayor que 30"
AGUJERO
"""

EJEMPLO_10_MENOR_O_IGUAL = """
# Menor o igual que (<=)
edad := 18;
PUERTA (edad <= 18)
  TRANSMITIR "Mayor de edad o cumpleaños"
AGUJERO
"""

EJEMPLO_11_IGUALDAD = """
# Igualdad (=)
codigo := 1234;
codigoEsperado := 1234;
PUERTA (codigo = codigoEsperado)
  TRANSMITIR "Código correcto"
CAMINO
  TRANSMITIR "Código incorrecto"
AGUJERO
"""

EJEMPLO_12_DESIGUALDAD = """
# Desigualdad (<>)
estado1 := 5;
estado2 := 10;
PUERTA (estado1 <> estado2)
  TRANSMITIR "Estados diferentes"
CAMINO
  TRANSMITIR "Estados iguales"
AGUJERO
"""

EJEMPLO_13_RANGO = """
# Rango (..) - usado en bucles
RUTA i := 1 .. 10
  TRANSMITIR (i)
AGUJERO
# Itera de 1 a 10
"""

# ═══════════════════════════════════════════════════════════════════════════
# 4. OPERACIONES DE ASIGNACIÓN (:=)
# ═══════════════════════════════════════════════════════════════════════════

EJEMPLO_14_ASIGNACION_SIMPLE = """
# Asignación simple
nombre := 5;
valor := 100;
"""

EJEMPLO_15_ASIGNACION_DESDE_EXPRESION = """
# Asignación desde expresión
x := 10;
y := 20;
suma := x + y;
TRANSMITIR (suma);
"""

EJEMPLO_16_ASIGNACION_ENCADENADA = """
# Asignación actualizada
contador := 0;
contador := contador + 1;
contador := contador + 1;
contador := contador + 1;
TRANSMITIR (contador);
# Resultado: 3
"""

# ═══════════════════════════════════════════════════════════════════════════
# 5. CONTROL DE FLUJO (IF/ELSE, WHILE, FOR, INFINITE LOOP)
# ═══════════════════════════════════════════════════════════════════════════

EJEMPLO_17_CONDICIONAL_SIMPLE = """
# Condicional simple - PUERTA (if)
numero := 15;
PUERTA (numero > 10)
  TRANSMITIR "Es mayor que 10"
AGUJERO
"""

EJEMPLO_18_CONDICIONAL_COMPLETA = """
# Condicional completa - PUERTA / CAMINO (if/else)
calificacion := 75;
PUERTA (calificacion >= 90)
  TRANSMITIR "Sobresaliente"
CAMINO
  PUERTA (calificacion >= 70)
    TRANSMITIR "Aprobado"
  CAMINO
    TRANSMITIR "Reprobado"
  AGUJERO
AGUJERO
"""

EJEMPLO_19_BUCLE_WHILE = """
# Bucle while - ORBITA
contador := 0;
ORBITA (contador < 5)
  TRANSMITIR (contador)
  contador := contador + 1
AGUJERO
# Imprime: 0, 1, 2, 3, 4
"""

EJEMPLO_20_BUCLE_FOR = """
# Bucle for - RUTA (con rango .. )
RUTA i := 1 .. 5
  TRANSMITIR (i)
AGUJERO
# Imprime: 1, 2, 3, 4, 5
"""

EJEMPLO_21_BUCLE_INFINITO = """
# Bucle infinito - INFINITO
contador := 0;
INFINITO
  TRANSMITIR (contador)
  contador := contador + 1
  PUERTA (contador >= 5)
    HORIZONTE
  AGUJERO
AGUJERO
# Se sale del bucle cuando contador >= 5
"""

EJEMPLO_22_BREAK = """
# Break en bucle - HORIZONTE
ORBITA (1)
  SEÑAL (numero)
  PUERTA (numero = 0)
    HORIZONTE
  AGUJERO
AGUJERO
"""

# ═══════════════════════════════════════════════════════════════════════════
# 6. FUNCIONES (MISION, VOLVER)
# ═══════════════════════════════════════════════════════════════════════════

EJEMPLO_23_FUNCION_SIMPLE = """
# Función simple - MISION / VOLVER
MISION calcularCuadrado (numero)
  resultado := numero * numero
  VOLVER (resultado)
AGUJERO

# Usar función
cuadrado := calcularCuadrado (5)
TRANSMITIR (cuadrado)
# Resultado: 25
"""

EJEMPLO_24_FUNCION_MULTIPLOS = """
# Función sin retorno explícito
MISION saludar (nombre)
  TRANSMITIR "Hola "
  TRANSMITIR (nombre)
AGUJERO

saludar ("Inter_Lexer")
"""

# ═══════════════════════════════════════════════════════════════════════════
# 7. ENTRADA/SALIDA (TRANSMITIR, SEÑAL)
# ═══════════════════════════════════════════════════════════════════════════

EJEMPLO_25_ENTRADA_SALIDA = """
# TRANSMITIR = print (salida)
# SEÑAL = input (entrada)

TRANSMITIR "Ingrese su edad:"
edad := SEÑAL
PUERTA (edad >= 18)
  TRANSMITIR "Mayor de edad"
CAMINO
  TRANSMITIR "Menor de edad"
AGUJERO
"""

# ═══════════════════════════════════════════════════════════════════════════
# 8. PROGRAMA COMPLETO - EJEMPLO INTEGRAL
# ═══════════════════════════════════════════════════════════════════════════

PROGRAMA_COMPLETO = """
# PROGRAMA COMPLETO: Calculadora de factorial

MISION factorial (n)
  PUERTA (n <= 1)
    VOLVER (1)
  CAMINO
    resultado := n * factorial (n - 1)
    VOLVER (resultado)
  AGUJERO
AGUJERO

# Programa principal
TRANSMITIR "Cálculo de Factorial"
TRANSMITIR "Ingrese número:"
numero := SEÑAL

resultado := factorial (numero)

TRANSMITIR "Factorial de "
TRANSMITIR (numero)
TRANSMITIR " es "
TRANSMITIR (resultado)
"""

PROGRAMA_CICLO = """
# PROGRAMA: Suma de números del 1 al 100
suma := 0;
RUTA i := 1 .. 100
  suma := suma + i
AGUJERO
TRANSMITIR "Suma 1..100: "
TRANSMITIR (suma)
# Resultado: 5050
"""

PROGRAMA_VALIDACION = """
# PROGRAMA: Validación de contraseña
contraseña := "12345";
intentos := 0;

ORBITA (intentos < 3)
  TRANSMITIR "Ingrese contraseña:"
  ingreso := SEÑAL
  
  PUERTA (ingreso = contraseña)
    TRANSMITIR "Acceso permitido"
    HORIZONTE
  CAMINO
    intentos := intentos + 1
    PUERTA (intentos < 3)
      TRANSMITIR "Contraseña incorrecta, intente de nuevo"
    CAMINO
      TRANSMITIR "Acceso denegado - demasiados intentos"
    AGUJERO
  AGUJERO
AGUJERO
"""

# ═══════════════════════════════════════════════════════════════════════════
# RESUMEN DE CAPACIDADES
# ═══════════════════════════════════════════════════════════════════════════

RESUMEN = """
✅ OPERACIONES ARITMÉTICAS:
   +  Suma
   -  Resta
   *  Multiplicación
   /  División
   Con precedencia correcta: * / antes que + -

✅ OPERACIONES LÓGICAS:
   &&  AND lógico
   ||  OR lógico
   !   NOT (negación)

✅ OPERACIONES DE COMPARACIÓN:
   >   Mayor que
   <   Menor que
   >=  Mayor o igual
   <=  Menor o igual
   =   Igual
   <>  Diferente
   ..  Rango (en bucles)

✅ ASIGNACIÓN:
   :=  Asignación

✅ CONTROL DE FLUJO:
   PUERTA ... AGUJERO       if { ... }
   CAMINO                   else
   ORBITA ... AGUJERO       while { ... }
   RUTA i := a .. b AGUJERO for i = a to b { ... }
   INFINITO ... AGUJERO     while(true) { ... }
   HORIZONTE                break
   VOLVER                   return

✅ FUNCIONES:
   MISION nombre (param) ... AGUJERO  function { ... }
   VOLVER (valor)                      return value

✅ ENTRADA/SALIDA:
   TRANSMITIR (variable)   print variable
   SEÑAL                   input variable

TOTAL: Inter_Lexer soporta completamente todas las operaciones básicas
de un lenguaje de programación usando palabras reservadas temáticas.
"""

if __name__ == "__main__":
    print(RESUMEN)
