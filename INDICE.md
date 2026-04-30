# 📖 Índice de Documentación - Proyecto Inter_Lexer

## 🗂️ Estructura de Archivos

### Documentación de Contexto
- **[contexto.md](contexto.md)** - **LEER PRIMERO**
  - Explicación completa del proyecto
  - Historial del código C++ original
  - Descripción de las 15 palabras reservadas Interstellar
  - Requerimientos del analizador léxico
  - Estado actual y próximos pasos

### Documentación Técnica
- **[ESPECIFICACION.md](ESPECIFICACION.md)** - Especificación técnica detallada
  - Categorías de tokens con patrones
  - Validaciones exactas para cada token
  - Tabla completa de palabras reservadas
  - Tipos de error con códigos E001-E006
  - Principio de análisis: Maximal Munch
  - Estructura de salida esperada
  - Ejemplo completo de análisis

### Guía del Proyecto
- **[README.md](README.md)** - Introducción rápida
  - Resumen visual de las 15 palabras
  - Estructura del proyecto
  - Fases de desarrollo
  - Próximos pasos

### Plan de Implementación
- **[plan.md](../session-state/*/plan.md)** - Plan detallado por fases
  - Fase 1: Preparación ✅
  - Fase 2: Analizador Léxico
  - Fase 3: Validaciones y Pruebas
  - Fase 4: Documentación
  - Fase 5: Extensiones futuras

---

## 📚 Guía de Lectura Recomendada

### Para nuevos en el proyecto:
1. Leer **README.md** (5 min) - Visión general
2. Leer **contexto.md** (15 min) - Entender requisitos
3. Referirse a **ESPECIFICACION.md** durante desarrollo

### Para desarrolladores:
1. **ESPECIFICACION.md** - Requisitos exactos
2. **plan.md** - Roadmap de implementación
3. Código fuente en `src/`

### Para pruebas:
1. **ESPECIFICACION.md** - Casos de prueba
2. `tests/test_lexer.py` - Pruebas unitarias
3. `tests/samples/` - Archivos de ejemplo

---

## 🎯 Las 15 Palabras en un Vistazo

```
CONDICIONALES          CICLOS                 FUNCIONES
├─ PUERTA (if)         ├─ ORBITA (while)       ├─ MISION (function)
└─ CAMINO (else)       └─ TRAYECTORIA (for)    ├─ VOLVER (return)
                                               └─ AGUJERO (end)

VARIABLES              ESTRUCTURAS            CONTROL
├─ NAVE (var)          ├─ DIMENSION (class)    ├─ HORIZONTE (break)
├─ TRANSMITIR (print)  └─ ESTACION (module)    ├─ CUANTICO (switch)
└─ SEÑAL (input)                               └─ TIEMPORELATIVO (while true)
```

---

## 🔍 Referencia Rápida

### Validaciones Clave
| Elemento | Regla | Error |
|----------|-------|-------|
| Identificador | Max 10 caracteres, empieza con letra | E001 |
| Número | 0-100 | E003 |
| Cadena | Entre comillas dobles | E004 |
| Símbolo | En lista permitida | E005 |

### Operadores
- Aritméticos: `+`, `-`, `*`, `/`, `:=`
- Relacionales: `>=`, `<=`, `<>`, `..`, `>`, `<`, `=`

### Símbolos Especiales
- Bloques: `{`, `}`
- Arreglos: `[`, `]`
- Agrupación: `(`, `)`
- Separadores: `,`, `;`

---

## 📝 Archivos Generados vs. Por Crear

### ✅ Completado (Contexto y Especificación)
```
✓ contexto.md
✓ ESPECIFICACION.md
✓ README.md
✓ INDICE.md (este archivo)
```

### ⏳ Por Crear (Desarrollo)
```
src/
  ├─ tokens.py         # Definiciones de TokenType y Token
  ├─ errors.py         # Manejo de errores
  └─ lexer.py          # Clase Lexer principal

tests/
  ├─ test_lexer.py     # Pruebas unitarias
  └─ samples/          # Archivos de ejemplo

docs/
  ├─ manual_usuario.md     # Manual con ejemplos
  └─ documento_tecnico.md  # Documentación de arquitectura

requirements.txt         # Dependencias Python
```

---

## 🚀 Cómo Empezar

1. **Entender el proyecto**: Lee `contexto.md` completo
2. **Conocer especificaciones**: Estudia `ESPECIFICACION.md`
3. **Ver plan**: Revisa `plan.md` para fases
4. **Implementar**: Sigue el orden en `plan.md`

---

## 💡 Tips

- Mantén `ESPECIFICACION.md` abierta mientras codificas
- Usa los ejemplos de `contexto.md` para validación
- Las pruebas guían la implementación correcta
- Los 6 códigos de error (E001-E006) son obligatorios

---

## 📞 Notas Importantes

- El proyecto usa **Python 3.8+**
- Principio clave: **Maximal Munch** en tokenización
- Los errores deben ser específicos con código (E001-E006)
- La tabla de símbolos usa IDs pares (0, 2, 4, ...)
- Las palabras reservadas son case-sensitive

---

**Última actualización**: 28 de Abril, 2026
**Versión**: 1.0 - Preparación Completa
