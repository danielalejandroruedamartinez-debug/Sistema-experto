# Sistema Experto de Recomendación de Plataformas de Streaming (2026)

Sistema experto simple, escrito en Python puro (reglas `if / elif / else`), que recomienda la plataforma de streaming más adecuada según **precio**, **géneros preferidos** y **valoración media** de las series disponibles.

Este proyecto implementa la base de conocimiento descrita en el informe *"Recomendación de plataformas de streaming en 2026: sistema experto"*, sustituyendo la lógica difusa completa por un motor de reglas explícitas y explicables, más sencillo de leer y mantener.
 # Equipo:
 . Daniel alejandro
 . Santiago baez
 . Tomas zorro
 . Juan esteban
---
# PROMT

necesito el redme o la base de conocimiento/reglas de un sistema experto en que plataforma de streaming seria mejor suscribirse este 2026 teniendo en cuenta,precio,generos y valoracion general de las series de cada plataforma
@Investiga a fondo
---
## Índice

1. [Introducción](#introducción)
2. [Requisitos](#requisitos)
3. [Instalación](#instalación)
4. [Uso](#uso)
5. [Datos de plataformas](#datos-de-plataformas)
6. [Reglas de decisión](#reglas-de-decisión)
7. [Perfiles de usuario](#perfiles-de-usuario)
8. [Ejemplo de uso](#ejemplo-de-uso)
9. [Actualización de datos](#actualización-de-datos)
10. [Estructura del proyecto](#estructura-del-proyecto)
11. [Limitaciones y trabajo futuro](#limitaciones-y-trabajo-futuro)

---

## Introducción

El objetivo del sistema es recomendar, entre las principales plataformas de streaming (Netflix, Amazon Prime Video, Disney+, HBO Max, Apple TV+ y Paramount+), la opción que mejor se ajusta a un usuario según tres criterios:

- **Costo**: precio del plan más económico disponible.
- **Géneros de interés**: cobertura del catálogo en los géneros que le gustan al usuario.
- **Valoración**: calidad media (rating IMDb aproximado) de las series de cada plataforma.

El sistema aplica un conjunto de reglas tipo `SI ... ENTONCES ...` y devuelve un **ranking justificado**, mostrando qué reglas se activaron para cada plataforma.

---

## Requisitos

- Python 3.8 o superior.
- No requiere librerías externas (solo módulos estándar: `sys`).

**Entradas del sistema:**
- Presupuesto mensual máximo (USD).
- Lista de géneros preferidos.
- Prioridad del usuario: `precio`, `calidad` o `equilibrado`.

**Salidas del sistema:**
- Ranking de plataformas ordenado por puntaje (score).
- Justificación textual de cada regla aplicada.
- Recomendación principal.

---

## Instalación

No requiere instalación de dependencias. Solo clona o descarga el archivo del proyecto:

```bash
git clone <url-del-repositorio>
cd <carpeta-del-proyecto>
```

---

## Uso

### Modo interactivo

Ejecuta el script y responde las preguntas por consola:

```bash
python3 sistema_experto_streaming.py
```

El sistema preguntará:
1. Presupuesto máximo mensual.
2. Géneros favoritos (separados por coma).
3. Prioridad: precio, calidad o equilibrio.

### Modo demo

Ejecuta un caso de ejemplo predefinido (presupuesto $12, géneros drama + ciencia ficción, prioridad equilibrada), igual al ejemplo del informe original:

```bash
python3 sistema_experto_streaming.py --demo
```

---

## Datos de plataformas

Cada plataforma se define en el diccionario `PLATAFORMAS` con los siguientes atributos:

| Campo | Descripción |
|---|---|
| `precio` | Precio mensual del plan más económico (USD) |
| `rating` | Puntuación media aproximada en IMDb |
| `generos` | Lista de géneros fuertes del catálogo |
| `catalogo` | Descripción cualitativa del tamaño/enfoque del catálogo |

Ejemplo de estructura de datos:

```python
"Netflix": {
    "precio": 8.99,
    "rating": 7.0,
    "generos": ["drama", "comedia", "ciencia ficcion", "thriller", "infantil"],
    "catalogo": "muy amplio",
}
```

Los datos actuales incluyen: **Netflix, Amazon Prime Video, Disney+, HBO Max, Apple TV+ y Paramount+**, con valores de referencia de EE. UU./Europa para 2026.

---

## Reglas de decisión

El motor de inferencia (`calcular_score`) aplica cuatro bloques de reglas, sumando o restando puntos a cada plataforma:

1. **Regla de presupuesto**
   - Si el precio supera el presupuesto del usuario → penalización fuerte.
   - Si el precio es bajo/medio/alto (dentro de presupuesto) → suma puntos decrecientes.

2. **Regla de valoración**
   - Clasifica el rating en `muy alta / alta / media / baja` y asigna puntos proporcionales.

3. **Regla de coincidencia de géneros**
   - Cuenta cuántos géneros preferidos por el usuario cubre cada plataforma y suma puntos según el número de coincidencias (0 a 3+).

4. **Regla de prioridad del usuario**
   - Ajuste final según si el usuario prioriza `precio`, `calidad` o `equilibrado`.

Cada regla activada se guarda como texto en `justificacion`, para que la recomendación sea transparente y auditable.

---

## Perfiles de usuario

El sistema no usa perfiles predefinidos por nombre, sino que los deriva dinámicamente de tres parámetros:

| Parámetro | Ejemplo de perfil resultante |
|---|---|
| Presupuesto bajo + prioridad "precio" | Ahorrador |
| Géneros de ciencia ficción/drama + prioridad "calidad" | Cinéfilo exigente |
| Géneros familiares/infantiles | Consumidor familiar |
| Presupuesto medio + prioridad "equilibrado" | Usuario equilibrado |

Esto permite adaptar el sistema a cualquier combinación de preferencias sin necesidad de definir perfiles fijos.

---

## Ejemplo de uso

**Entrada:**
```json
{"presupuesto": 12, "generos": ["drama", "ciencia ficcion"], "prioridad": "equilibrado"}
```

**Salida (resumen):**
```
1. Apple TV+  (score: 10)
   Precio: $6.99/mes | Rating medio: 7.01/10
2. Netflix  (score: 9)
   Precio: $8.99/mes | Rating medio: 7.0/10
3. Amazon Prime Video  (score: 9)
   Precio: $8.99/mes | Rating medio: 6.8/10

RECOMENDACIÓN PRINCIPAL: Apple TV+ (score 10)
```

Puedes reproducir este resultado ejecutando `python3 sistema_experto_streaming.py --demo`.

---

## Actualización de datos

Los datos de `PLATAFORMAS` deben revisarse periódicamente, ya que precios y catálogos cambian con frecuencia:

- **Precios**: revisar mensualmente en las páginas oficiales de cada servicio (aumentan típicamente 1–2 veces al año).
- **Catálogo/géneros**: sincronizar trimestralmente con fuentes como IMDb o TMDb.
- **Ratings**: actualizar mensualmente según nuevas críticas y estrenos.

Para actualizar, edita directamente los valores dentro del diccionario `PLATAFORMAS` en `sistema_experto_streaming.py`.

---

## Estructura del proyecto

```
.
├── sistema_experto_streaming.py   # Código fuente del sistema experto
└── README.md                      # Este documento
```

---

## Limitaciones y trabajo futuro

- Los precios y catálogos son valores de referencia (EE. UU./Europa) y no distinguen por región/país.
- El sistema usa reglas discretas (`if/elif`) en vez de lógica difusa completa, por lo que los límites entre categorías son fijos y no graduales.
- Trabajo futuro:
  - Añadir soporte multi-región (precios y catálogo por país).
  - Exportar resultados a JSON/CSV.
  - Sustituir las reglas discretas por funciones de pertenencia difusas (trapezoidales) para un modelo más fiel al informe original.
  - Incorporar más plataformas y actualización automática de datos vía API/scraping.
