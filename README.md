# Proyecto de NLP en Python

Proyecto de programación en Python para analizar archivos de texto (`.txt`). El programa lee un archivo, limpia el texto, saca estadísticas básicas y calcula si el sentimiento general es positivo, negativo o neutro.

## Archivos

- `main.py`: archivo principal que conecta las funciones y muestra los resultados.
- `entrada_salida.py`: abre la ventana para elegir el `.txt` y valida que sí tenga contenido.
- `diccionarios.py`: tiene las *stopwords* y los diccionarios de sentimientos con su puntaje.
- `limpieza_nlp.py`: limpia el texto y regresa la lista de palabras filtradas.
- `conteo.py`: calcula las estadísticas generales y el Top 5.
- `sentimientos.py`: suma los puntajes positivos y negativos, saca porcentajes y define el sentimiento final.

## Cómo correrlo

Solo se necesita Python 3 (`tkinter` ya viene incluido, no hay que instalar nada con `pip`).

1. Clona o descarga el repositorio.
2. Abre la terminal en la carpeta del proyecto y corre:

```bash
python main.py
```

3. Elige cualquier archivo `.txt` en la ventana que se abre.

## Notas

Como el análisis revisa palabra por palabra y `"no"` está en las *stopwords*, todavía no detecta negaciones (por ejemplo, `"no es bueno"` lo cuenta como positivo) ni sarcasmo.