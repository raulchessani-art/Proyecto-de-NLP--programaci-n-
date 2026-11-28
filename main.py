from entrada_salida import validar
from conteo import conteo
from limpieza_nlp import limpiar
from sentimientos import analizar_senti
texto = validar()
if texto is not None:
    palabras_limpias = limpiar(texto)
    estas = conteo(texto, palabras_limpias)
    print(estas)
    sentimiento = analizar_senti(palabras_limpias)
    print(sentimiento)
    palabras_limpias = limpiar(texto) 
