# LLM LinkedIn POC

POC para generar posts de LinkedIn + prompt coherente para imagen.

## Quickstart (local)
1. Copia `.env.example` a `.env` y añade `OPENAI_API_KEY`.
2. `docker-compose up --build`
3. Abrir http://localhost:8501

## Estructura
- src/agents.py: Implementación de agentes (LinkedInCopyAgent, ImagePromptAgent)
- src/orchestrator.py: Orquestador simple
- src/app.py: Streamlit demo

## Cambiar a LLM local
- Implementar wrapper en `agents.py` y usar `LLM_PROVIDER=local` en .env

## .env.example
OPENAI_API_KEY=tu_api_key_aqui
LLM_PROVIDER=openai

## Cómo ejecutar (local, rápido)

Crea .env con tu OPENAI_API_KEY.

Desde la raíz del repo:

Docker: docker-compose up --build

O sin docker: pip install -r requirements.txt y streamlit run src/app.py

Abre http://localhost:8501