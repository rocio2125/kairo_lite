# 🤖 AI SQL Generator - Groq & Llama 3.3

Este proyecto es una herramienta interactiva diseñada para transformar consultas en **lenguaje natural** a código **GoogleSQL** optimizado. Utiliza la potencia del modelo `llama-3.3-70b-versatile` a través de la API de **Groq** para ofrecer respuestas instantáneas con una interfaz moderna y funcional.

## ✨ Características

* **Generación de SQL**: Convierte peticiones complejas en consultas SQL válidas basadas en el esquema proporcionado.
* **Formateo Profesional**: El código generado se limpia, se indenta y se estandariza (palabras clave en mayúsculas) automáticamente mediante la librería `sqlparse`.
* **Explicación Detallada**: Proporciona un desglose línea por línea de la lógica aplicada en la consulta.
* **Interfaz Streamlit**: Frontend ligero que incluye resaltado de sintaxis y manejo de errores.

## 🚀 Instalación y Uso

### 1. Preparación del entorno
Clona este repositorio y asegúrate de tener Python 3.10 o superior. Instala las dependencias necesarias:

bash
```pip install -r requirements.txt```

### 2. Configuración de API Key
Crea un archivo .env en la raíz del proyecto y añade tu clave de Groq:

Fragmento de código
```GROQ_API_KEY=tu_gsk_clave_aqui```

### 3. Ejecución
Para lanzar la aplicación, ejecuta el archivo del frontend:

Bash
```streamlit run front.py```

---

### 4. Resumen de la Estructura de Carpetas
Para que todo funcione, tu carpeta debe verse así:

```text
nombre-de-tu-proyecto/
├── .env                # Tu clave de API (No se sube a GitHub)
├── .gitignore          # Filtro para archivos privados
├── app.py              # Función llamada al LLM
├── front.py            # El código de la interfaz de Streamlit
├── README.md           # La descripción del proyecto
└── requirements.txt    # Las librerías necesarias