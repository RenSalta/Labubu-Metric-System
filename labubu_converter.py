# ──────────────────────────────────────────────
# MEDIDAS DEL LABUBU (en cm)
# ──────────────────────────────────────────────
LABUBU = {
    "total":  17.0,
    "cabeza": 22.5,
    "torso":  6.75,
    "pierna": 3.0,
    "brazo":  2.5,
}

# ──────────────────────────────────────────────
# TABLA DE CONVERSIÓN
# Todo se convierte a cm como unidad puente.
# labubus = valor_en_cm / LABUBU["total"]
# ──────────────────────────────────────────────
TO_CM = {
    # ── Longitud estándar ──────────────────────
    "mm":           0.1,
    "cm":           1.0,
    "m":            100.0,
    "km":           100_000.0,
    "in":           2.54,           # pulgada
    "ft":           30.48,          # pie
    "yd":           91.44,          # yarda
    "mi":           160_934.4,      # milla terrestre
    "nmi":          185_200.0,      # milla náutica

    # ── Unidades raras / astronómicas ──────────
    "au":           1.496e13,       # Unidad Astronómica (Tierra-Sol)
    "ly":           9.461e17,       # Año luz
    "pc":           3.086e18,       # Pársec
    "kpc":          3.086e21,       # Kilopársec
    "mpc":          3.086e24,       # Megapársec
    "ls":           2.998e10,       # Segundo luz
    "lm":           1.799e12,       # Minuto luz
    "lh":           1.079e13,       # Hora luz
    "ld":           2.590e14,       # Día luz
    "planck":       1.616e-33,      # Longitud de Planck
    "angstrom":     1e-8,           # Ångström (escala atómica)
    "fm":           1e-13,          # Fentómetro (escala nuclear)
    "league":       482_803.2,      # Legua
    "furlong":      20_116.8,       # Furlong
    "fathom":       182.88,         # Braza náutica
    "cubit":        45.72,          # Codo (medida bíblica)

    # ── Partes del Labubu como unidades ────────
    "labubu":       LABUBU["total"],
    "cabeza":       LABUBU["cabeza"],
    "torso":        LABUBU["torso"],
    "pierna":       LABUBU["pierna"],
    "brazo":        LABUBU["brazo"],
}

# Nombres legibles para mostrar
UNIT_NAMES = {
    "mm":       "milímetros",
    "cm":       "centímetros",
    "m":        "metros",
    "km":       "kilómetros",
    "in":       "pulgadas",
    "ft":       "pies",
    "yd":       "yardas",
    "mi":       "millas",
    "nmi":      "millas náuticas",
    "au":       "unidades astronómicas",
    "ly":       "años luz",
    "pc":       "pársecs",
    "kpc":      "kilopársecs",
    "mpc":      "megapársecs",
    "ls":       "segundos luz",
    "lm":       "minutos luz",
    "lh":       "horas luz",
    "ld":       "días luz",
    "planck":   "longitudes de Planck",
    "angstrom": "ångströms",
    "fm":       "fentómetros",
    "league":   "leguas",
    "furlong":  "furlongs",
    "fathom":   "brazas náuticas",
    "cubit":    "codos",
    "labubu":   "labubus completos",
    "cabeza":   "cabezas de labubu",
    "torso":    "torsos de labubu",
    "pierna":   "piernas de labubu",
    "brazo":    "brazos de labubu",
}


# ──────────────────────────────────────────────
# FUNCIÓN PRINCIPAL DE CONVERSIÓN
# ──────────────────────────────────────────────
def convertir(valor: float, unidad: str) -> dict:
    """
    Convierte un valor en cualquier unidad a su equivalente en labubus.

    Parámetros:
        valor  : número a convertir (float)
        unidad : clave de unidad (str), ej: "m", "ly", "ft"

    Retorna:
        dict con:
          - cm          : valor en centímetros
          - labubus     : altura total
          - cabezas     : en cabezas de labubu
          - torsos      : en torsos de labubu
          - piernas     : en piernas de labubu
          - brazos      : en brazos de labubu
    """
    unidad = unidad.lower().strip()

    if unidad not in TO_CM:
        unidades_disponibles = ", ".join(sorted(TO_CM.keys()))
        raise ValueError(
            f"Unidad '{unidad}' no reconocida.\n"
            f"Unidades disponibles: {unidades_disponibles}"
        )

    cm = valor * TO_CM[unidad]

    return {
        "valor_original": valor,
        "unidad":         unidad,
        "cm":             cm,
        "labubus":        cm / LABUBU["total"],
        "cabezas":        cm / LABUBU["cabeza"],
        "torsos":         cm / LABUBU["torso"],
        "piernas":        cm / LABUBU["pierna"],
        "brazos":         cm / LABUBU["brazo"],
    }


# ──────────────────────────────────────────────
# FORMATEADOR INTELIGENTE DE NÚMEROS
# ──────────────────────────────────────────────
def fmt(n: float) -> str:
    """Formatea un número de forma legible según su magnitud."""
    if n == 0:
        return "0"
    abs_n = abs(n)
    if abs_n >= 1_000_000_000:
        return f"{n:.4e}"
    if abs_n >= 1_000_000:
        return f"{n:,.2f}"
    if abs_n >= 1_000:
        return f"{n:,.2f}"
    if abs_n >= 0.01:
        return f"{n:.4f}"
    return f"{n:.4e}"


# ──────────────────────────────────────────────
# IMPRESIÓN BONITA DEL RESULTADO
# ──────────────────────────────────────────────
def imprimir_resultado(valor: float, unidad: str):
    """Convierte e imprime el resultado con formato."""
    try:
        r = convertir(valor, unidad)
    except ValueError as e:
        print(f"\n  Error: {e}\n")
        return

    nombre_unidad = UNIT_NAMES.get(unidad.lower(), unidad)

    print()
    print("  ╔══════════════════════════════════════════════╗")
    print(f"  ║  {fmt(valor)} {nombre_unidad}")
    print("  ╠══════════════════════════════════════════════╣")
    print(f"  ║  = {fmt(r['cm'])} cm")
    print("  ║")
    print(f"  ║  Altura total:  {fmt(r['labubus'])} labubus")
    print(f"  ║  Cabezas:       {fmt(r['cabezas'])} cabezas de labubu")
    print(f"  ║  Torsos:        {fmt(r['torsos'])} torsos de labubu")
    print(f"  ║  Piernas:       {fmt(r['piernas'])} piernas de labubu")
    print(f"  ║  Brazos:        {fmt(r['brazos'])} brazos de labubu")
    print("  ╚══════════════════════════════════════════════╝")
    print()


# ──────────────────────────────────────────────
# MODO INTERACTIVO (loop de preguntas)
# ──────────────────────────────────────────────
def modo_interactivo():
    print()
    print("  ╔══════════════════════════════════════╗")
    print("  ║    CONVERTIDOR DE UNIDADES LABUBU    ║")
    print("  ╚══════════════════════════════════════╝")
    print()
    print("  Escribe 'unidades' para ver todas las opciones.")
    print("  Escribe 'salir' para terminar.")
    print()

    while True:
        try:
            entrada = input("  Valor y unidad (ej: 1.8 m  /  1 ly  /  100 ft): ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n  ¡Hasta luego!")
            break

        if entrada.lower() == "salir":
            print("\n  ¡Hasta luego!")
            break

        if entrada.lower() == "unidades":
            print()
            print("  Unidades disponibles:")
            for k, v in UNIT_NAMES.items():
                print(f"    {k:<12} {v}")
            print()
            continue

        partes = entrada.split()
        if len(partes) != 2:
            print("  Formato: <número> <unidad>   ejemplo: 1.8 m")
            continue

        try:
            valor = float(partes[0].replace(",", "."))
            unidad = partes[1]
            imprimir_resultado(valor, unidad)
        except ValueError:
            print(f"  '{partes[0]}' no es un número válido.")


# ──────────────────────────────────────────────
# EJEMPLOS DE USO COMO MÓDULO
# ──────────────────────────────────────────────
def ejemplos():
    casos = [
        (1.70,   "m",    "Una persona promedio"),
        (1,      "ly",   "Un año luz"),
        (1,      "au",   "Una unidad astronómica (Tierra-Sol)"),
        (324,    "m",    "Torre Eiffel"),
        (8849,   "m",    "Monte Everest"),
        (1,      "mi",   "Una milla"),
        (1,      "pc",   "Un pársec"),
        (1,      "planck", "Una longitud de Planck"),
    ]

    print()
    print("  ══════════════════════════════════════════════════")
    print("   EJEMPLOS DE CONVERSIÓN A LABUBUS")
    print("  ══════════════════════════════════════════════════")

    for valor, unidad, descripcion in casos:
        r = convertir(valor, unidad)
        nombre = UNIT_NAMES.get(unidad, unidad)
        print(f"\n  {descripcion}")
        print(f"    {fmt(valor)} {nombre}  →  {fmt(r['labubus'])} labubus")

    print()
    print("  ══════════════════════════════════════════════════")
    print()


# ──────────────────────────────────────────────
# PUNTO DE ENTRADA
# ──────────────────────────────────────────────
if __name__ == "__main__":
    ejemplos()
    modo_interactivo()
