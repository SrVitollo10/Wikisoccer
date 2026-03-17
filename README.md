# WikiSoccer ⚽

WikiSoccer es una aplicación de escritorio hecha en **Python** con **Tkinter** que funciona como un asistente inteligente especializado únicamente en **fútbol**, usando la API de **Gemini**.

La aplicación abre una interfaz gráfica en pantalla completa, permite escribir preguntas sobre fútbol y responde usando inteligencia artificial.  
Si el usuario pregunta sobre otro tema, el sistema indica que solo se especializa en fútbol.

---

## Características

- Interfaz gráfica moderna con Tkinter
- Pantalla completa al iniciar
- Chat interactivo entre usuario e IA
- Especialización exclusiva en fútbol
- Integración con Gemini API
- Respuesta en español
- Validación previa para evitar responder temas no relacionados con fútbol
- Uso de hilos para evitar que la interfaz se congele mientras responde la IA

---

## Tecnologías usadas

- Python 3
- Tkinter
- Google GenAI / Gemini API
- python-dotenv

---

## Estructura del proyecto

```text
Wikisoccer/
│
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── prompt_builder.py
│   └── tutor.py
│
├── .env
├── .gitignore
├── gui_app.py
├── requirements.txt
└── README.md