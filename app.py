# app.py
import streamlit as st
from datetime import datetime
from zoneinfo import ZoneInfo
import comansa_datos as db

st.set_page_config(
    page_title="Diagnóstico Grúas - Comansa",
    page_icon="🏗️",
    layout="centered",
)

# Encabezado principal
st.title("🏗️ Diagnóstico Eléctrico de Grúas")
st.caption(
    f"**{db.INFO_MAQUINA['marca']} {db.INFO_MAQUINA['modelo']}** | "
    f"Potencia: {db.INFO_MAQUINA['potencia']} | Esquema: `{db.INFO_MAQUINA['esquema']}`"
)

# Bloque desplegable de seguridad
with st.expander("⚠️ PROTOCOLO DE SEGURIDAD OBLIGATORIO (Leer antes de intervenir)", expanded=False):
    for regla in db.PROTOCOLO_SEGURIDAD:
        st.warning(regla)

# Pestañas principales de la app
tab1, tab2, tab3, tab4 = st.tabs([
    "🔍 Caza-Fallas",
    "📖 Componentes",
    "📏 Verificador Medidas",
    "📋 Reporte",
])

# ==========================================
# PESTAÑA 1: ASISTENTE CAZA-FALLAS
# ==========================================
with tab1:
    st.subheader("Asistente de Diagnóstico Guiado")
    sintoma = st.selectbox(
        "Selecciona el síntoma que presenta la grúa:",
        list(db.FALLAS.keys()),
    )

    falla_actual = db.FALLAS[sintoma]
    st.info(f"⏱️ **Tiempo estimado de intervención:** {falla_actual['tiempo']}")

    for idx, paso in enumerate(falla_actual["pasos"], 1):
        st.markdown(f"**Paso {idx}:** {paso['pregunta']}")
        respuesta = st.radio(
            f"Resultado paso {idx}:",
            ["Pendiente", "Sí", "No"],
            key=f"{sintoma}_{idx}",
            horizontal=True,
        )

        if respuesta == "No":
            st.error(f"🛠️ **DIAGNÓSTICO:** {paso['no']}")
            break
        elif respuesta == "Sí":
            if paso["si"] == "continuar":
                st.success("✅ Correcto. Continúa con el siguiente paso.")
            else:
                st.error(f"🛠️ **DIAGNÓSTICO:** {paso['si']}")
                break
        else:
            break

# ==========================================
# PESTAÑA 2: BUSCADOR DE COMPONENTES
# ==========================================
with tab2:
    st.subheader("Consulta de Siglas y Sistemas")
    col1, col2 = st.columns([2, 1])

    with col1:
        busqueda = st.text_input("Buscar por sigla o palabra (ej: BCR30, MTE, freno):").strip().lower()
    with col2:
        sistemas = ["Todos", "Alimentación", "Mando", "Elevación", "Giro", "Carro", "Limitadores"]
        filtro_sistema = st.selectbox("Filtrar por sistema:", sistemas)

    encontrados = 0
    for sigla, datos in db.COMPONENTES.items():
        coincide_sistema = filtro_sistema == "Todos" or datos["sistema"] == filtro_sistema
        coincide_texto = (
            busqueda == ""
            or busqueda in sigla.lower()
            or busqueda in datos["nombre"].lower()
            or busqueda in datos["funcion"].lower()
        )

        if coincide_sistema and coincide_texto:
            encontrados += 1
            with st.container(border=True):
                st.markdown(f"### `{sigla}` — {datos['nombre']}")
                st.caption(f"Sistema: **{datos['sistema']}**")
                st.write(datos["funcion"])

    if encontrados == 0:
        st.warning("No se encontraron componentes con ese filtro.")

# ==========================================
# PESTAÑA 3: VERIFICADOR DE MEDIDAS EN CAMPO
# ==========================================
with tab3:
    st.subheader("Verificador de Tolerancias y Ajustes")

    st.markdown("#### 1. Control de Frenos (Entrehierro y Pastilla)")
    freno_sel = st.selectbox("Selecciona el freno a medir:", ["Elevación", "Carro", "Giro"])
    c1, c2 = st.columns(2)
    with c1:
        entrehierro = st.number_input("Entrehierro medido (mm):", min_value=0.0, max_value=5.0, value=0.8, step=0.05)
    with c2:
        desgaste = st.number_input("Desgaste de pastilla K (mm):", min_value=0.0, max_value=5.0, value=0.5, step=0.1)

    limites_freno = {
        "Elevación": (0.3, 1.0),
        "Carro": (0.7, 1.2),
        "Giro": (0.7, 1.2),
    }
    min_e, max_e = limites_freno[freno_sel]

    if min_e <= entrehierro <= max_e:
        st.success(f"✅ Entrehierro de {freno_sel} OK ({entrehierro} mm está dentro de {min_e} – {max_e} mm).")
    else:
        st.error(f"⚠️ Entrehierro FUERA DE RANGO ({entrehierro} mm). Debe estar entre {min_e} y {max_e} mm.")

    if desgaste <= 1.5:
        st.success(f"✅ Pastilla OK ({desgaste} mm ≤ 1.5 mm máximo).")
    else:
        st.error(f"🛑 REEMPLAZAR DISCO: Desgaste ({desgaste} mm) supera el límite de 1.5 mm.")

    st.divider()
    st.markdown("#### 2. Valores de Referencia Rápida")
    c_t, c_g = st.columns(2)
    with c_t:
        st.markdown("**Ajuste de Térmicos:**")
        st.write("- **MTE** (Elevación): `45 A`")
        st.write("- **MTFE** (Freno elev.): `2.0 A`")
        st.write("- **MTG** (Giro): `32 A`")
        st.write("- **MTFG** (Freno giro): `1.3 A`")
        st.write("- **MTC** (Carro): `6.3 A`")
        st.write("- **MTM** (Montaje): `10 A`")
    with c_g:
        st.markdown("**Modulador Giro (BCR30 / BPR10):**")
        st.write("- **P1** (Vel. 1): `9 Vdc`")
        st.write("- **P2** (Vel. 2): `2 Vdc`")
        st.write("- **P3** (Frenada): `9 Vdc`")
        st.write("- **P4** (Tiempo freno): `12 s`")
        st.write("- **BPR10** (1ª Vel.): `360 Vac` *(375 Vac ajuste en caliente)*")

# ==========================================
# PESTAÑA 4: GENERADOR DE REPORTE PARA WHATSAPP
# ==========================================
with tab4:
    st.subheader("Generar Reporte Técnico de Intervención")
    tecnico = st.text_input("Nombre del técnico:")
    obra = st.text_input("Obra / Ubicación:")
    falla_rep = st.selectbox("Falla atendida:", list(db.FALLAS.keys()), key="rep_falla")
    accion_rep = st.text_area("Acción correctiva realizada y mediciones tomadas:")

    if st.button("Generar texto de reporte"):
        fecha = datetime.now(ZoneInfo("America/Bogota")).strftime("%d/%m/%Y %H:%M")
        texto_reporte = (
            f"*REPORTE TÉCNICO - GRÚA TORRE*\n"
            f"📅 Fecha: {fecha}\n"
            f"🏗️ Equipo: {db.INFO_MAQUINA['marca']} {db.INFO_MAQUINA['modelo']} (Serie {db.INFO_MAQUINA['serie']})\n"
            f"📍 Obra: {obra or 'No especificada'}\n"
            f"👷 Técnico: {tecnico or 'No especificado'}\n"
            f"⚠️ Falla reportada: {falla_rep}\n"
            f"🛠️ Acción / Diagnóstico: {accion_rep or 'Pendiente de detallar'}"
        )
        st.text_area("Copia este texto y pégalo en WhatsApp:", value=texto_reporte, height=200)
