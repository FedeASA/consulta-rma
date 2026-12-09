"""
form.py — Pantalla de aviso: el formulario RMA se mudó.

El formulario anterior quedó dado de baja (2026-12-09) y su código completo se
conserva en form_legacy.py. Esta página solo informa el cambio y lleva al
formulario nuevo; no carga datos ni se conecta a la planilla.

Contingencia (volver a habilitar el formulario viejo):
  Streamlit Cloud > app del formulario > Settings > Main file path: form_legacy.py
"""
import streamlit as st

URL_FORMULARIO_NUEVO = "https://rma.altavistasa.com.ar/formulario"
URL_CONSULTA = "https://rma.altavistasa.com.ar/consulta"

st.set_page_config(page_title="Formulario RMA - ALTAVISTA SA", layout="centered")

# --- Misma estética que el formulario anterior ---
st.markdown("""
    <style>
    .block-container { padding-top: 4.5rem; }
    /* Botón principal: azul clarito, ancho completo, texto oscuro legible */
    .st-key-btn_nuevo a {
        min-height: 3.6rem; font-size: 1.15rem;
        background-color: #a8d8f5 !important;
        border: 1px solid #7cc2ec !important;
    }
    .st-key-btn_nuevo a, .st-key-btn_nuevo a p { color: #0b2a4a !important; font-weight: 700 !important; font-size: 1.15rem !important; }
    .st-key-btn_nuevo a:hover { background-color: #8ccbf1 !important; border-color: #5fb3e6 !important; }
    .aviso-caja {
        border: 1px solid rgba(128, 128, 128, 0.35);
        border-radius: 0.5rem;
        padding: 1.6rem 1.8rem;
        text-align: center;
        line-height: 1.6;
        font-size: 1.05rem;
    }
    .aviso-caja .titulo-aviso { font-size: 1.35rem; font-weight: 700; margin-bottom: 0.4rem; }
    .aviso-url { font-weight: 700; color: #4fa8dc; }
    .nota-chica { text-align: center; font-size: 0.9rem; opacity: 0.75; margin-top: 1.2rem; }
    </style>
""", unsafe_allow_html=True)

# --- Cabecera (igual que antes) ---
st.markdown("<h1 style='text-align: center;'>Solicitud de RMA / DEVOLUCION</h1>", unsafe_allow_html=True)
st.markdown("---")

# --- Aviso de cambio ---
st.markdown(
    f"""
    <div class="aviso-caja">
        <div class="titulo-aviso">📢 Nuestro formulario de RMA cambió de dirección</div>
        Para cargar una nueva solicitud de RMA o devolución, ingrese al nuevo formulario en<br>
        <span class="aviso-url">rma.altavistasa.com.ar/formulario</span>
    </div>
    """,
    unsafe_allow_html=True
)
st.markdown("<div style='height:1rem'></div>", unsafe_allow_html=True)

with st.container(key="btn_nuevo"):
    st.link_button("👉 Ir al nuevo formulario de RMA", URL_FORMULARIO_NUEVO, use_container_width=True)

st.markdown(
    f"<div class='nota-chica'>¿Quiere ver el estado de un caso? "
    f"Consulte casos anteriores y nuevos en <a href='{URL_CONSULTA}' target='_blank'>rma.altavistasa.com.ar/consulta</a>.</div>",
    unsafe_allow_html=True
)

# --- Idioma: marcar la página como español para que el navegador no ofrezca traducirla ---
import streamlit.components.v1 as _components
_components.html("""
<script>
(function () {
  function marcar(doc) {
    try {
      doc.documentElement.lang = "es";
      doc.documentElement.setAttribute("translate", "no");
      if (!doc.querySelector('meta[name="google"]')) {
        var m = doc.createElement("meta");
        m.name = "google"; m.content = "notranslate";
        doc.head.appendChild(m);
      }
    } catch (e) {}
  }
  marcar(window.parent.document);
  try { marcar(window.top.document); } catch (e) {}
})();
</script>
""", height=0)
