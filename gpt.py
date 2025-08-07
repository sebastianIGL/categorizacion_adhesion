import re
import pandas as pd

# Cargar el archivo CSV original
ruta_csv = "datos_filtrados.csv"
df = pd.read_csv(ruta_csv, encoding='utf-8', sep=';')

# Definir función para clasificar motivos
def clasificar_motivo(texto):
    texto = str(texto).lower()

    # Categorías con sus respectivas palabras clave
    categorias = {
        "Buena experiencia con ejecutivos": [
            "buena atención", "buena atencion", "amabilidad", "trato", "profesionalismo", "ejecutiv", 
            "asesoría", "asesoria", "respuesta rápida", "respuesta oportuna", "atencion clara"
        ],
        "Mala experiencia con la competencia (ej. ACHS)": [
            "achs", "problemas con", "cambio de mutual", "me cambie", "experiencia negativa", "deficiencia"
        ],
        "Recomendación de terceros": [
            "recomendación", "me recomendaron", "buenas referencias", "referencia", "nos comentaron"
        ],
        "Obligación contractual": [
            "obligación", "por ley", "normativa", "requerimiento", "por mis trabajadores", "por normativa", 
            "pyme debe estar adherida", "obligacion"
        ],
        "Cercanía geográfica o conveniencia": [
            "cercanía", "ubicación", "cerca", "zona", "local", "presencia regional", "posicionamiento zonal"
        ],
        "Confianza en la mutual": [
            "confianza", "respaldo", "seguridad", "seriedad", "prestigio", "reputación", "trayectoria"
        ],
        "Costos o beneficios económicos": [
            "costo", "económico", "precio", "sin costo", "gratis", "beneficio económico", "bajo costo"
        ],
        "Prestaciones o herramientas destacadas de la Mutual": [
            "herramientas", "prestaciones", "infraestructura", "plataforma", "portal", 
            "prevención de riesgos", "gestión", "servicios", "asesoría", "apoyo en gestion"
        ],
    }

    # Evaluar texto contra categorías
    for categoria, palabras_clave in categorias.items():
        if any(palabra in texto for palabra in palabras_clave):
            return categoria

    # Si no se encuentra ninguna coincidencia
    return "Otro / No especificado"

# Aplicar la clasificación
df["CategoriaAdherencia"] = df["MotivoAdherencia"].apply(clasificar_motivo)

df.head()