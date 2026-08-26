def calcular_estadisticas_notas(notas):
    """Calcula estadísticas básicas sobre una lista de calificaciones."""
    if not notas:
        return {
            "total": 0,
            "promedio": 0.0,
            "aprobados": 0,
            "reprobados": 0,
            "nota_maxima": 0.0,
            "nota_minima": 0.0
        }

    total = 0
    suma = 0.0
    aprobados = 0
    reprobados = 0
    nota_maxima = notas[0]
    nota_minima = notas[0]

    for nota in notas:
        total += 1
        suma += nota
        if nota >= 3.0:
            aprobados += 1
        else:
            reprobados += 1
        if nota > nota_maxima:
            nota_maxima = nota
        if nota < nota_minima:
            nota_minima = nota

    return {
        "total": total,
        "promedio": round(suma / total, 2),
        "aprobados": aprobados,
        "reprobados": reprobados,
        "nota_maxima": nota_maxima,
        "nota_minima": nota_minima
    }
