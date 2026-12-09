"""
cargaweb.py — Pantalla de aviso: la consulta de casos RMA se mudó.

La consulta anterior quedó dada de baja (2026-12-09) y su código completo se
conserva en cargaweb_legacy.py. Esta página solo informa el cambio y lleva a la
consulta nueva (casos anteriores y nuevos); no se conecta a la planilla.

Si alguien entra con un link viejo de los mensajes (…/?rma=123), se le muestra
su número de caso para que lo tenga a mano al consultar en la página nueva.

Contingencia (volver a habilitar la consulta vieja):
  Streamlit Cloud > app de consulta > Settings > Main file path: cargaweb_legacy.py
"""
import html
import streamlit as st

URL_CONSULTA_NUEVA = "https://rma.altavistasa.com.ar/consulta"
URL_FORMULARIO_NUEVO = "https://rma.altavistasa.com.ar/formulario"

st.set_page_config(page_title="RMA ALTAVISTA SA", layout="centered")

# --- Misma estética que la consulta y el formulario anteriores ---
st.markdown("""
    <style>
    .block-container { padding-top: 4.5rem; }
    /* Botón principal: azul clarito, ancho completo, texto oscuro legible */
    .st-key-btn_nuevo a {
        min-height: 3.6rem;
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
    .aviso-caso { margin-top: 0.9rem; font-size: 1rem; }
    .aviso-caso b { font-size: 1.15rem; }
    .nota-chica { text-align: center; font-size: 0.9rem; opacity: 0.75; margin-top: 1.2rem; }
    </style>
""", unsafe_allow_html=True)

# --- Cabecera (igual que antes) ---
st.markdown("<h1 style='text-align: center;'>RMA ALTAVISTA SA</h1>", unsafe_allow_html=True)
st.markdown("---")

# Número de caso si vino en el link viejo (?rma=123); solo dígitos, por seguridad
_rma = "".join(ch for ch in str(st.query_params.get("rma", "")) if ch.isdigit())[:10]
linea_caso = (f"<div class='aviso-caso'>Su número de caso es <b>#{html.escape(_rma)}</b>: "
              f"tenga este número a mano para consultarlo.</div>") if _rma else ""

# --- Aviso de cambio ---
st.markdown(
    f"""
    <div class="aviso-caja">
        <div class="titulo-aviso">📢 La consulta de casos RMA cambió de dirección</div>
        Ahora puede consultar el estado de sus casos, anteriores y nuevos, en<br>
        <span class="aviso-url">rma.altavistasa.com.ar/consulta</span>
        {linea_caso}
    </div>
    """,
    unsafe_allow_html=True
)
st.markdown("<div style='height:1rem'></div>", unsafe_allow_html=True)

with st.container(key="btn_nuevo"):
    st.link_button("👉 Ir a la nueva consulta de casos", URL_CONSULTA_NUEVA, use_container_width=True)

st.markdown(
    f"<div class='nota-chica'>¿Necesita cargar una nueva solicitud de RMA o devolución? "
    f"Hágalo en <a href='{URL_FORMULARIO_NUEVO}' target='_blank'>rma.altavistasa.com.ar/formulario</a>.</div>",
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
