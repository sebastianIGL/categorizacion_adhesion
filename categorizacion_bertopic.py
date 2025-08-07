import pandas as pd
import re
import nltk
from collections import Counter

print("Descargando stopwords...")
nltk.download('stopwords')
from nltk.corpus import stopwords

print("Cargando datos CSV...")
ruta_csv = "Adhesion-6_Agosto_2025.csv"
df = pd.read_csv(ruta_csv, encoding='utf-8', sep=';')

print("Renombrando columnas y filtrando datos...")
df = df.rename(columns={
    'ID de respuesta': 'ID',
    '¿Cuales son las tres principales razones por las que te adheriste a Mutual de Seguridad?  Comentalas en orden de importancia': 'MotivoAdherencia'
})

df_filtrado = df[['ID', 'MotivoAdherencia']].dropna()

print("Procesando textos y eliminando stopwords...")
stopwords_es = set(stopwords.words('spanish'))

def limpiar_texto(texto):
    texto = str(texto).lower()
    texto = re.sub(r'[\W_]+', ' ', texto)
    return [word for word in texto.split() if word not in stopwords_es and len(word) > 2]

print("Contando palabras más frecuentes...")
palabras = df_filtrado['MotivoAdherencia'].apply(limpiar_texto).sum()

contador = Counter(palabras)
top_palabras = contador.most_common(50)

print("Guardando resultado en palabras_mas_frecuentes.csv...")
df_palabras = pd.DataFrame(top_palabras, columns=['Palabra', 'Frecuencia'])
df_palabras.to_csv('palabras_mas_frecuentes.csv', index=False, encoding='utf-8-sig')

print("¡Proceso finalizado!")

df_filtrado.to_csv('datos_filtrados.csv', index=False, encoding='utf-8-sig')
print("Datos filtrados guardados en datos_filtrados.csv")