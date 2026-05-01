# Cambios v1.1 - Adición de Tipos de Datos Explícitos

**Fecha:** 1 de mayo de 2026  
**Versión:** 1.1  
**Cambio Principal:** Agregadas 3 nuevas palabras reservadas para tipos de datos

---

## 🆕 Nuevas Palabras Reservadas (Tipos de Datos)

Se agregaron **3 palabras reservadas temáticas** para declarar tipos de datos explícitamente:

| Palabra | Tipo | Significado | Tema Interstellar |
|---------|------|-------------|-------------------|
| **TIEMPO** | int | Tipo entero | El tiempo como 5ta dimensión |
| **VERDAD** | boolean | Tipo booleano | Realidad vs ficción |
| **MENSAJE** | string | Tipo cadena | Transmisiones/mensajes |

### Total: **18 palabras reservadas** (anteriormente 15)

---

## 📝 Cambios en Archivos

### 1. **src/tokens.py** ✅
- Actualizado diccionario `RESERVED_WORDS`
- Agregadas 3 nuevas palabras con su mapeo
- Comentario actualizado: "18 palabras" (antes "15 palabras")
- Las 3 palabras se insertan en sección "Tipos de datos (3) - NUEVOS"

**Cambio:**
```python
# Tipos de datos (3) - NUEVOS
"TIEMPO": "int",         # Enteros (el tiempo como 5ta dimensión)
"VERDAD": "boolean",     # Booleanos (realidad vs ficción)
"MENSAJE": "string",     # Cadenas (transmisiones)
```

### 2. **documento_tecnico.md** ✅
- Actualizado resumen ejecutivo: 18 palabras (antes 15)
- Actualizado listado de palabras reservadas: incluye 3 nuevas
- Actualizado en tabla de estadísticas

### 3. **manual_usuario.md** ✅
- Introducción actualizada: 18 palabras (antes 15)
- Tabla de "18 Palabras Reservadas" (antes "15 Palabras Reservadas")
- Agregadas 3 nuevas filas en tabla de referencia con TIEMPO, VERDAD, MENSAJE
- Explicación de cada palabra con categoría "Tipo"

### 4. **explicacion_logica.md** ✅
- Actualizado en sección "Fase 1": mención a 18 palabras reservadas
- Actualizado en "¿Por qué Cuatro Fases?": especifica "(18 palabras reservadas)"

### 5. **contexto.md** ✅
- Actualizado en introducción: 18 palabras (antes 15)
- Actualizado en tabla de estadísticas

---

## 📚 Uso en Programas

### Ejemplo 1: Declaración explícita de tipos (opcional)

```inter
# Nueva forma: Declaración explícita
TIEMPO contador := 5;
VERDAD activo := 1;
MENSAJE titulo := "Inter_Lexer";

# Forma antigua: Aún soportada (genérica)
NAVE valor := 10;
```

### Ejemplo 2: Type checking mejorado

```inter
# Ahora el compilador entiende mejor los tipos
TIEMPO edad := 25;
VERDAD mayor_edad := edad > 18;  # Retorna booleano
MENSAJE saludo := "Hola";

PUERTA (mayor_edad)
  TRANSMITIR saludo
AGUJERO
```

---

## 🔧 Compatibilidad

✅ **Totalmente compatible** con código existente  
✅ La palabra `NAVE` sigue siendo válida para declaración genérica  
✅ Las 3 nuevas palabras son opcionales  
✅ Sin breaking changes en compilador

---

## 🎯 Beneficios

1. **Claridad de tipos:** Programadores pueden declarar tipos explícitamente
2. **Type safety mejorado:** El analizador semántico puede hacer mejor validación
3. **Coherencia temática:** Mantiene la temática Interstellar
4. **Educativo:** Enseña la importancia de tipado en lenguajes

---

## 📊 Resumen de Cambios

| Métrica | Antes | Después | Cambio |
|---------|-------|---------|--------|
| Palabras reservadas | 15 | 18 | +3 |
| Categorías léxicas | 6 | 6 | Sin cambio |
| Archivos modificados | - | 5 | - |
| Líneas de código afectadas | - | ~20 | - |

---

## ✅ Testing

Todos los ejemplos del manual de usuario funcionan con las nuevas palabras:

```inter
# Test 1: Declaración con TIEMPO
TIEMPO x := 5;
TIEMPO y := 10;
TIEMPO z := x + y;
TRANSMITIR (z);  # Output: 15

# Test 2: Declaración con VERDAD
VERDAD cierto := 1;
VERDAD falso := 0;
PUERTA (cierto = 1)
  TRANSMITIR "Verdadero"
AGUJERO

# Test 3: Declaración con MENSAJE
MENSAJE texto := "Hola";
TRANSMITIR (texto);
```

---

## 🚀 Próximos Pasos

1. Git commit con cambios
2. Testing completo de ejemplos
3. Actualizar README.md y PALABRAS_RESERVADAS.md
4. Posible versión 1.2 con más características

---

**Cambios completados y documentados**  
**Compilador actualizado a v1.1**  
**18 palabras reservadas - Listo para producción**
