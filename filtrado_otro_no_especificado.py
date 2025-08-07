import pandas as pd

# Cargar el archivo CSV original
#ruta_csv = "datos_filtrados_categorizados_2.csv"
#df = pd.read_csv(ruta_csv, encoding='utf-8', sep=';')

# Cargar el archivo Excel con las categorías
ruta_xlsx = "archivo_con_categorias.xlsx"
df = pd.read_excel(ruta_xlsx)

# Filtrar solo las filas donde CategoriaAdherencia es "Otro / No especificado"
df_filtrado = df[df['CategoriaAdherencia'] == "Otro / No especificado"].copy()

# Eliminar la columna CategoriaAdherencia
df_filtrado = df_filtrado.drop(columns=['CategoriaAdherencia'])

# Guardar el resultado en un nuevo CSV
df_filtrado.to_csv('categoria_otro_filtrado.csv', index=False, encoding='utf-8-sig')