"""Display model connectivity tests and response metrics."""

import streamlit as st
from pydantic import ValidationError

from llm import errors as llm_errors
from llm.chat import ChatClient, ChatMessage
from ui.models.providers import build_client

QUESTION = (
    "¿Qué significa que una organización sea un sistema abierto? "
    "Responde en dos frases y en español."
)

# QUESTION = "Responde únicamente listo."


def render_testing() -> None:
    """Send the fixed test prompt to the selected provider on demand."""
    provider = st.radio("Proveedor", ["Ollama (local)", "OpenAI (cloud)"])

    st.write(QUESTION)

    if not st.button("Probar modelo"):
        return

    # Load only the selected provider's settings.
    client: ChatClient
    try:
        client = build_client(provider)

        with st.spinner(f"Esperando respuesta de {provider}"):
            reply = client.chat([ChatMessage(role="user", content=QUESTION)])
    except llm_errors.LLMError as error:
        st.error(str(error))
        return
    except ValidationError:
        st.error(f"Revisa las credenciales para {provider}.")
        return
    except (OSError, ValueError, KeyError, TypeError) as error:
        st.error(f"La prueba con {provider} falló: {error}")
        return

    st.success(f"{reply.provider} respondió con {reply.model}.")
    st.write(reply.content)
    st.caption(f"Latencia: {reply.latency_seconds:.2f} s")

    if reply.input_tokens is not None:
        st.caption(f"Tokens de entrada: {reply.input_tokens}")

    if reply.output_tokens is not None:
        st.caption(f"Token de salida: {reply.output_tokens}")
