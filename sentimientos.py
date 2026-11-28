from diccionarios import palabras_neg, palabras_pos


def analizar_senti(palabras_limpias: list) -> dict:
    """Analiza el sentimiento del texto sumando el puntaje de palabras positivas
    y negativas, calcula sus porcentajes y devuelve los resultados en un diccionario."""
    cont_pos = 0
    cont_neg = 0
    for palabra in palabras_limpias:
        if palabra in palabras_pos:
            cont_pos += palabras_pos[palabra]
        elif palabra in palabras_neg:
            cont_neg += palabras_neg[palabra]

    if cont_pos > cont_neg:
        sentimiento = "Positivo"
    elif cont_neg > cont_pos:
        sentimiento = "Negativo"
    else:
        sentimiento = "Neutro"

    total = cont_pos + cont_neg
    if total > 0:
        porc_pos = round((cont_pos / total) * 100, 2)
        porc_neg = round((cont_neg / total) * 100, 2)
    else:
        porc_pos = 0
        porc_neg = 0

    resultado = {"positivo": cont_pos, "negativo": cont_neg, "porcentaje_pos": porc_pos, "porcentaje_neg": porc_neg, "sentimiento": sentimiento}
    return resultado

