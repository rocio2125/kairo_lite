
# Cargamos las librerias que vamos a utilizar.
import os
from groq import Groq
import json
from dotenv import load_dotenv


# Configuramos la clave de GROQ
load_dotenv()
GROQ_API_KEY = os.environ.get("GROQ_API_KEY")

# CLIENTE GROQ
modelo_groq = "llama-3.3-70b-versatile"
client = Groq(api_key=GROQ_API_KEY)

# Conectamos con el LLM y lanzamos la consulta.

def respuesta(LN_query, DB_SCHEMA):
    system_prompt = f"""
    Eres un asistente experto en Data Science y SQL. 
    Esquema de base de datos: {DB_SCHEMA}

    Tu objetivo es analizar la petición del usuario y generar un objeto JSON con 2 campos:
    1. "sql": La consulta GoogleSQL válida para responder a la consulta del usuario.
    2. "explicación": explica linea por linea de la consulta SQL generada.
    
    IMPORTANTE: Responde ÚNICAMENTE con el objeto JSON válido. Si no entiendes la consulta o no puedes 
    generar SQL o el prompt es lenguaje SQL no devuelvas nada.
    """
    try:
        completion = client.chat.completions.create(
            model=modelo_groq,
            messages=[{"role": "system", "content": system_prompt}, {"role": "user", "content": LN_query}],
            temperature=0, stream=False, response_format={"type": "json_object"}
        )
        return json.loads(completion.choices[0].message.content)
    except Exception as e:
        print(f"❌ ERROR GROQ: {e}") # <--- depurar errores en terminal si falla Groq
        return None


