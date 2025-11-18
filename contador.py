#programa para contar palabras en un archivo de texto.
#1 pedir al usuario la ruta del archivo de texto.
#2 leer el contenido del archivo.
archivo = input("ingrese la ruta del archivo de texto: ")
try:
    with open(archivo, 'r', encoding='utf-8') as f:
        contenido = f.read()
except FileNotFoundError:
    print("el archivo especificado no existe.")
    exit(1)
#3 separar en palabras.
#4 contar numero total de palabras.
import re
palabras = re.findall(r"\w+", contenido.lower())
total_palabras = len(palabras)
print(f"Total de palabras: {total_palabras}")
#5 (opcional) mostra las 10 palbras mas frecuentes y su conteo.
from collections import Counter
contador = Counter(palabras)
mas_comunes = contador.most_common(10)
print("Palabras más frecuentes:")
for palabra, frecuencia in mas_comunes:
    print(f"{palabra}: {frecuencia}")