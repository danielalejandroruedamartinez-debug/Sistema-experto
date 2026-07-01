# ---------------------------------------------------------------------------
# 1. BASE DE CONOCIMIENTO: datos de las plataformas
# ---------------------------------------------------------------------------
# Precio = plan más económico disponible (USD/mes, referencia EE.UU./Europa)
# Rating = puntuación media aproximada en IMDb de sus series destacadas
# Generos = lista de géneros fuertes de cada catálogo

PLATAFORMAS = {
    "Netflix": {
        "precio": 8.99,
        "rating": 7.0,
        "generos": ["drama", "comedia", "ciencia ficcion", "thriller", "infantil"],
        "catalogo": "muy amplio",
    },
    "Amazon Prime Video": {
        "precio": 8.99,
        "rating": 6.8,
        "generos": ["accion", "comedia", "drama", "deportes", "ciencia ficcion"],
        "catalogo": "amplio",
    },
    "Disney+": {
        "precio": 6.00,
        "rating": 6.5,
        "generos": ["familiar", "fantasia", "accion", "infantil", "documental"],
        "catalogo": "medio (franquicias)",
    },
    "HBO Max": {
        "precio": 10.99,
        "rating": 7.5,
        "generos": ["drama", "thriller", "comedia", "ciencia ficcion"],
        "catalogo": "medio (calidad premium)",
    },
    "Apple TV+": {
        "precio": 6.99,
        "rating": 7.01,
        "generos": ["drama", "ciencia ficcion", "documental"],
        "catalogo": "reducido pero de autor",
    },
    "Paramount+": {
        "precio": 8.99,
        "rating": 6.7,
        "generos": ["drama", "deportes", "accion", "infantil"],
        "catalogo": "medio",
    },
}

GENEROS_VALIDOS = sorted({g for p in PLATAFORMAS.values() for g in p["generos"]})


# ---------------------------------------------------------------------------
# 2. FUNCIONES DE APOYO (equivalentes simplificados a "conjuntos difusos")
# ---------------------------------------------------------------------------

def clasificar_precio(precio):
    """Clasifica el precio en categorías usando if/elif."""
    if precio <= 7:
        return "bajo"
    elif precio <= 10:
        return "medio"
    else:
        return "alto"


def clasificar_rating(rating):
    """Clasifica la valoración media usando if/elif."""
    if rating >= 7.3:
        return "muy alta"
    elif rating >= 6.8:
        return "alta"
    elif rating >= 6.0:
        return "media"
    else:
        return "baja"


def coincidencia_generos(generos_usuario, generos_plataforma):
    """Cuenta cuántos géneros preferidos por el usuario cubre la plataforma."""
    coincidencias = 0
    for g in generos_usuario:
        if g in generos_plataforma:
            coincidencias += 1
    return coincidencias


# ---------------------------------------------------------------------------
# 3. MOTOR DE INFERENCIA (reglas if / elif / else)
# ---------------------------------------------------------------------------

def calcular_score(nombre, datos, presupuesto, generos_usuario, prioridad_calidad):
    """
    Calcula un puntaje (0-10) para una plataforma según reglas explícitas.
    prioridad_calidad: "precio", "calidad" o "equilibrado"
    """
    precio = datos["precio"]
    rating = datos["rating"]
    cat_precio = clasificar_precio(precio)
    cat_rating = clasificar_rating(rating)
    match_generos = coincidencia_generos(generos_usuario, datos["generos"])

    score = 0
    justificacion = []

    # --- Regla de presupuesto (descarta o penaliza) -----------------------
    if precio > presupuesto:
        score -= 5
        justificacion.append(f"Precio (${precio}) supera el presupuesto (${presupuesto}) -> penalización fuerte")
    elif cat_precio == "bajo":
        score += 3
        justificacion.append("Precio bajo -> +3")
    elif cat_precio == "medio":
        score += 2
        justificacion.append("Precio medio -> +2")
    else:
        score += 1
        justificacion.append("Precio alto pero dentro de presupuesto -> +1")

    # --- Regla de valoración de calidad ------------------------------------
    if cat_rating == "muy alta":
        score += 4
        justificacion.append("Valoración muy alta -> +4")
    elif cat_rating == "alta":
        score += 3
        justificacion.append("Valoración alta -> +3")
    elif cat_rating == "media":
        score += 2
        justificacion.append("Valoración media -> +2")
    else:
        score += 1
        justificacion.append("Valoración baja -> +1")

    # --- Regla de coincidencia de géneros -----------------------------------
    if match_generos >= 3:
        score += 4
        justificacion.append(f"Coincide en {match_generos} géneros preferidos -> +4")
    elif match_generos == 2:
        score += 3
        justificacion.append("Coincide en 2 géneros preferidos -> +3")
    elif match_generos == 1:
        score += 1
        justificacion.append("Coincide en 1 género preferido -> +1")
    else:
        score += 0
        justificacion.append("Sin coincidencia de géneros -> +0")

    # --- Regla de prioridad del usuario (ajuste final) ----------------------
    if prioridad_calidad == "calidad" and cat_rating in ("alta", "muy alta"):
        score += 2
        justificacion.append("Usuario prioriza calidad y la plataforma la tiene -> +2")
    elif prioridad_calidad == "precio" and cat_precio == "bajo":
        score += 2
        justificacion.append("Usuario prioriza precio y la plataforma es económica -> +2")
    elif prioridad_calidad == "equilibrado" and cat_precio != "alto" and cat_rating != "baja":
        score += 1
        justificacion.append("Usuario busca equilibrio y la plataforma cumple ambos -> +1")

    return score, justificacion


def recomendar(presupuesto, generos_usuario, prioridad_calidad):
    """Recorre todas las plataformas y devuelve un ranking ordenado."""
    resultados = []
    for nombre, datos in PLATAFORMAS.items():
        score, justificacion = calcular_score(
            nombre, datos, presupuesto, generos_usuario, prioridad_calidad
        )
        resultados.append({
            "plataforma": nombre,
            "score": score,
            "precio": datos["precio"],
            "rating": datos["rating"],
            "justificacion": justificacion,
        })

    # Ordenar de mayor a menor score
    resultados.sort(key=lambda r: r["score"], reverse=True)
    return resultados


# ---------------------------------------------------------------------------
# 4. INTERFAZ DE USUARIO (consola)
# ---------------------------------------------------------------------------

def pedir_generos():
    print(f"\nGéneros disponibles: {', '.join(GENEROS_VALIDOS)}")
    entrada = input("Escribe tus géneros favoritos separados por coma: ").strip().lower()
    generos = [g.strip() for g in entrada.split(",") if g.strip()]
    # Validación simple con if/else
    generos_validados = []
    for g in generos:
        if g in GENEROS_VALIDOS:
            generos_validados.append(g)
        else:
            print(f"  (Aviso: '{g}' no está en la lista de géneros conocidos, se ignora)")
    return generos_validados


def pedir_presupuesto():
    while True:
        entrada = input("¿Cuál es tu presupuesto máximo mensual en USD? ").strip()
        try:
            presupuesto = float(entrada)
            if presupuesto <= 0:
                print("  El presupuesto debe ser mayor que 0.")
                continue
            return presupuesto
        except ValueError:
            print("  Por favor introduce un número válido.")


def pedir_prioridad():
    print("\n¿Qué priorizas más?")
    print("  1. Precio bajo")
    print("  2. Calidad / valoración alta")
    print("  3. Equilibrio entre ambos")
    while True:
        opcion = input("Elige 1, 2 o 3: ").strip()
        if opcion == "1":
            return "precio"
        elif opcion == "2":
            return "calidad"
        elif opcion == "3":
            return "equilibrado"
        else:
            print("  Opción no válida, intenta de nuevo.")


def mostrar_resultados(resultados, top_n=3):
    print("\n" + "=" * 60)
    print("RECOMENDACIÓN DEL SISTEMA EXPERTO")
    print("=" * 60)
    for i, r in enumerate(resultados[:top_n], start=1):
        print(f"\n{i}. {r['plataforma']}  (score: {r['score']})")
        print(f"   Precio: ${r['precio']}/mes | Rating medio: {r['rating']}/10")
        print("   Justificación:")
        for j in r["justificacion"]:
            print(f"     - {j}")
    print("\n" + "=" * 60)
    mejor = resultados[0]
    print(f"RECOMENDACIÓN PRINCIPAL: {mejor['plataforma']} (score {mejor['score']})")
    print("=" * 60)


def main():
    print("=" * 60)
    print(" SISTEMA EXPERTO DE RECOMENDACIÓN DE STREAMING (2026)")
    print("=" * 60)

    presupuesto = pedir_presupuesto()
    generos_usuario = pedir_generos()
    prioridad = pedir_prioridad()

    resultados = recomendar(presupuesto, generos_usuario, prioridad)
    mostrar_resultados(resultados)


# ---------------------------------------------------------------------------
# 5. MODO DEMO (sin input, para pruebas rápidas)
# ---------------------------------------------------------------------------

def demo():
    """Ejecuta un caso de ejemplo igual al del informe: presupuesto $12,
    géneros drama y ciencia ficción, prioridad equilibrada."""
    print("\n--- MODO DEMO: presupuesto=$12, géneros=[drama, ciencia ficcion] ---")
    resultados = recomendar(
        presupuesto=12,
        generos_usuario=["drama", "ciencia ficcion"],
        prioridad_calidad="equilibrado",
    )
    mostrar_resultados(resultados)


if __name__ == "__main__":
    import sys

    if "--demo" in sys.argv:
        demo()
    else:
        main()