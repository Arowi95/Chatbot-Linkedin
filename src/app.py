# src/app.py
import streamlit as st
import os
from orchestrator import Orchestrator
from langchain import OpenAI
from agents import get_llm

st.set_page_config(page_title="LinkedIn Auto Post POC", layout="centered")

st.title("POC: Generador LinkedIn + Prompt de imagen")
st.caption("Genera un post optimizado para LinkedIn y un prompt coherente para crear la imagen.")

with st.form("input_form"):
    tema = st.text_area("Tema", value="Cómo mejorar la visibilidad de tu producto SaaS sin gastar en ads")
    audiencia = st.text_input("Audiencia", value="CTOs, Product Managers")
    objetivo = st.selectbox("Objetivo", ["branding", "autoridad", "lead", "engagement"])
    tono = st.selectbox("Tono", ["profesional", "cercano", "divulgativo", "amistoso"])
    idioma = st.selectbox("Idioma", ["español", "inglés", "francés", "italiano"], index=0)
    perfil = st.text_area("Perfil de la marca/persona (opcional)", value="Empresa SaaS B2B, tono profesional")
    submitted = st.form_submit_button("Generar post + prompt")

if submitted:
    try:
        llm = get_llm()
    except Exception as e:
        st.error(f"Error inicializando LLM: {e}")
        st.stop()

    orchestrator = Orchestrator(llm=llm)
    payload = {
        "tema": tema,
        "audiencia": audiencia,
        "objetivo": objetivo,
        "tono": tono,
        "idioma": idioma,
        "perfil": perfil or "Sin perfil"
    }
    with st.spinner("Generando..."):
        result = orchestrator.generate_linkedin_with_image_prompt(payload)

    st.subheader("Post generado (listo para copiar)")
    st.write(result["post"])

    st.subheader("Prompt para imagen (en inglés)")
    st.code(result["image_prompt"])

    st.info("Siguiente paso: conectar ImageGenAgent (Stable Diffusion) para generar la imagen real desde este prompt.")

    if submitted:
        try:
            llm = get_llm()
        except Exception as e:
            st.error(f"Error inicializando LLM: {e}")
            st.stop()

    orchestrator = Orchestrator(llm=llm)

    payload = {
        "tema": tema,
        "audiencia": audiencia,
        "objetivo": objetivo,
        "tono": tono,
        "idioma": idioma,
        "perfil": perfil or "Sin perfil"
    }

    with st.spinner("Generando post e imagen..."):
        result = orchestrator.generate_linkedin_post_with_image(payload)

    st.subheader("Post para LinkedIn")
    st.write(result["post"])

    st.subheader("Imagen generada")
    st.image(result["image_path"], use_container_width=True)

    st.subheader("Prompt usado para la imagen")
    st.code(result["image_prompt"])
    with st.spinner("Generando post e imagen..."):
        result = orchestrator.generate_linkedin_post_with_image(payload)
    st.subheader("Post para LinkedIn")

    st.caption(f"Reintentos de calidad realizados: {result['retries']}")
    st.write(result["post"])

with st.spinner("Generando post, imagen y paquete..."):
    result = orchestrator.generate_and_package(payload)

st.subheader("Post para LinkedIn")
st.write(result["post"])

st.subheader("Imagen generada")
st.image(result["image_path"], use_container_width=True)

st.subheader("Prompt final usado para la imagen")
st.code(result["image_prompt"])

st.caption(f"Reintentos de calidad realizados: {result['retries']}")

with open(result["zip_path"], "rb") as f:
    st.download_button(
        label="📦 Descargar paquete listo para publicar",
        data=f,
        file_name="linkedin_content_package.zip",
        mime="application/zip"
    )

