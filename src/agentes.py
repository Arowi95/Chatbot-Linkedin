# src/agents.py
import os
from typing import Dict
from langchain import PromptTemplate, LLMChain
from langchain.llms import OpenAI

# Simple wrapper factory so later puedas cambiar a un LLM local
def get_llm():
    provider = os.environ.get("LLM_PROVIDER", "openai")
    if provider == "openai":
        api_key = os.environ.get("OPENAI_API_KEY")
        if not api_key:
            raise EnvironmentError("Set OPENAI_API_KEY in env")
        return OpenAI(temperature=0.2, openai_api_key=api_key, max_tokens=500)
    else:
        # fallback: raise or implement a local provider wrapper here
        raise NotImplementedError("Local LLM provider not configured. Set LLM_PROVIDER=openai or add local wrapper.")

# LinkedInCopyAgent: genera texto optimizado para LinkedIn
class LinkedInCopyAgent:
    def __init__(self, llm=None):
        self.llm = llm or get_llm()
        self.template = PromptTemplate(
            input_variables=[
                "tema", "audiencia", "objetivo", "tono", "idioma", "perfil"
            ],
            template=(
                "Eres un experto en creación de contenido para LinkedIn.\n\n"
                "Genera un post optimizado para LinkedIn con las siguientes reglas:\n"
                "- Empieza con un HOOK fuerte (1-2 líneas).\n"
                "- Usa párrafos cortos y aire visual.\n"
                "- Aporta valor real, no marketing vacío.\n"
                "- Termina con una llamada a la acción natural.\n"
                "- Añade entre 3 y 5 hashtags relevantes.\n"
                "- Idioma: {idioma}\n"
                "- Tono: {tono}\n"
                "- Audiencia: {audiencia}\n"
                "- Objetivo del post: {objetivo}\n"
                "- Perfil de la marca/persona: {perfil}\n\n"
                "Tema del post:\n{tema}\n\n"
                "Devuelve SOLO el texto final del post."
            )
        )
        self.chain = LLMChain(llm=self.llm, prompt=self.template)

    def generate(self, payload: Dict) -> str:
        # payload keys: tema, audiencia, objetivo, tono, idioma, perfil
        out = self.chain.run(payload)
        return out.strip()

# ImagePromptAgent: extrae prompt visual en inglés del post
class ImagePromptAgent:
    def __init__(self, llm=None):
        self.llm = llm or get_llm()
        self.template = PromptTemplate(
            input_variables=["linkedin_post"],
            template=(
                "Analiza el siguiente post de LinkedIn y genera un prompt claro para una imagen en INGLÉS "
                "que lo represente visualmente.\n\n"
                "Reglas:\n"
                "- La imagen debe reforzar el mensaje principal del texto.\n"
                "- Estilo profesional, limpio, moderno.\n"
                "- Evita texto dentro de la imagen.\n"
                "- Ideal para LinkedIn (formato cuadrado o vertical).\n\n"
                "Post:\n\"\"\"\n{linkedin_post}\n\"\"\"\n\n"
                "Devuelve SOLO el prompt de imagen en inglés, en una sola línea."
            )
        )
        self.chain = LLMChain(llm=self.llm, prompt=self.template)

    def generate_prompt(self, linkedin_post: str) -> str:
        out = self.chain.run({"linkedin_post": linkedin_post})
        return out.strip()
