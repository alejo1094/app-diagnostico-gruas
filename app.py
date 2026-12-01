# app.py
import csv
import io
import uuid
from collections import Counter
from datetime import datetime
from zoneinfo import ZoneInfo

import streamlit as st
from supabase import Client, create_client

import comansa_datos as db

st.set_page_config(
    page_title="Diagnóstico electrico de Grúas",
    page_icon="🏗️",
    layout="centered",
)

# ==========================================
# CONEXIÓN A SUPABASE
# ==========================================
@st.cache_resource
def obtener_cliente_supabase() -> Client | None:
    try:
        url = st.secrets["SUPABASE_URL"]
        key = st.secrets["SUPABASE_KEY"]
        return create_client(url, key)
    except Exception:
        return None


supabase = obtener_cliente_supabase()


def cargar_reportes():
    if not supabase:
        return []
    try:
        res = supabase.table("reportes_fallas").select("*").order("id", desc=True).execute()
        return res.data or []
    except Exception as e:
        st.warning(f"No se pudo leer el historial de Supabase: {e}")
        return []


def subir_foto_supabase(archivo_foto):
    if not supabase or archivo_foto is None:
        return None
    extension = "jpg" if "jpeg" in archivo_foto.type else "png"
    nombre_archivo = f"{datetime.now().strftime('%Y%m%d_%H%M%S')}_{uuid.uuid4().hex[:6]}.{extension}"
    supabase.storage.from_("evidencias").upload(
        path=nombre_archivo,
        file=archivo_foto.getvalue(),
        file_options={"content-type": archivo_foto.type},
    )
    return supabase.storage.from_("evidencias").get_public_url(nombre_archivo)


# ==========================================
# ENCABEZADO PRINCIPAL
# ==========================================
st.title("🏗️ Diagnóstico electrico de Grúas")
st.caption(
    f"**{db.INFO_MAQUINA['marca']} {db.INFO_MAQUINA['modelo']}** | "
    f"Potencia: {db.INFO_MAQUINA['potencia']} | Esquema: `{db.INFO_MAQUINA['esquema']}`"
)

if not supabase:
    st.info("ℹ️ Modo sin base de datos: configura `SUPABASE_URL` y `SUPABASE_KEY` en Secrets para activar el historial y fotos.")

with st.expander("⚠️ PROTOCOLO DE SEGURIDAD OBLIGATORIO (Leer antes de intervenir)", expanded=False):
    for regla in db.PROTOCOLO_SEGURIDAD:
        st.warning(regla)

# Cargamos los reportes guardados para alimentar el aprendizaje
reportes_historicos = cargar_reportes()

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "🔍 Caza-Fallas",
    "📖 Componentes",
    "📏 Medidas",
    "📋 Reporte",
    "🗂️ Historial",
])

# ==========================================
# PESTAÑA 1: ASISTENTE CAZA-FALLAS + APRENDIZAJE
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

    # Bloque de aprendizaje basado en casos reales de obra
    st.divider()
    st.markdown("### 🧠 Experiencia real en obra para este síntoma")
    casos_similares = [r for r in reportes_historicos if r.get("sintoma") == sintoma]

    if not casos_similares:
        st.caption("Aún no hay reportes registrados en campo para este síntoma. Cuando guardes uno en 'Reporte', aparecerá aquí automáticamente.")
    else:
        conteo_comp = Counter(r.get("componente", "Sin especificar") for r in casos_similares)
        resumen = " | ".join([f"**{comp}** ({cant}x)" for comp, cant in conteo_comp.most_common(3)])
        st.success(f"📊 **Causas más frecuentes reportadas ({len(casos_similares)} casos):** {resumen}")

        for caso in casos_similares[:5]:
            titulo = f"📅 {caso.get('fecha_local', '')} — Componente: {caso.get('componente', 'N/A')} ({caso.get('obra', 'Obra N/A')})"
            with st.expander(titulo):
                st.write(f"**Técnico:** {caso.get('tecnico', 'N/A')}")
                st.write(f"**Solución aplicada:** {caso.get('accion', 'Sin detalle')}")
                if caso.get("foto_url"):
                    st.image(caso["foto_url"], caption="Evidencia fotográfica", use_container_width=True)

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
            fallas_comp = [r for r in reportes_historicos if r.get("componente") == sigla]
            with st.container(border=True):
                st.markdown(f"### `{sigla}` — {datos['nombre']}")
                st.caption(f"Sistema: **{datos['sistema']}** | Reportes en campo: **{len(fallas_comp)}**")
                st.write(datos["funcion"])
                if fallas_comp:
                    ultimo = fallas_comp[0]
                    st.info(f"Último correctivo ({ultimo.get('fecha_local', '')}): {ultimo.get('accion', '')}")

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
# PESTAÑA 4: REPORTE + GUARDADO EN SUPABASE + FOTOS
# ==========================================
with tab4:
    st.subheader("Registrar Intervención y Generar Reporte")
    tecnico = st.text_input("Nombre del técnico:")
    obra = st.text_input("Obra / Ubicación:")
    falla_rep = st.selectbox("Síntoma / Falla atendida:", list(db.FALLAS.keys()), key="rep_falla")

    opciones_comp = list(db.COMPONENTES.keys()) + ["Otro / Cableado / Mecánico"]
    componente_rep = st.selectbox("Componente principal causante:", opciones_comp)

    accion_rep = st.text_area("Causa encontrada, mediciones y acción correctiva realizada:")

    st.markdown("**Evidencia fotográfica (opcional):**")
    modo_foto = st.radio("¿Cómo deseas adjuntar la foto?", ["Sin foto", "Subir de galería", "Tomar con cámara"], horizontal=True)
    archivo_foto = None
    if modo_foto == "Subir de galería":
        archivo_foto = st.file_uploader("Selecciona una imagen", type=["jpg", "jpeg", "png"])
    elif modo_foto == "Tomar con cámara":
        archivo_foto = st.camera_input("Toma la foto de la falla o medición")

    if st.button("💾 Guardar en base de datos y generar reporte", type="primary"):
        fecha = datetime.now(ZoneInfo("America/Bogota")).strftime("%d/%m/%Y %H:%M")
        foto_url = None

        if supabase:
            with st.spinner("Guardando reporte y subiendo evidencia..."):
                try:
                    if archivo_foto is not None:
                        foto_url = subir_foto_supabase(archivo_foto)

                    nuevo_registro = {
                        "fecha_local": fecha,
                        "marca_modelo": f"{db.INFO_MAQUINA['marca']} {db.INFO_MAQUINA['modelo']}",
                        "obra": obra or "No especificada",
                        "tecnico": tecnico or "No especificado",
                        "sintoma": falla_rep,
                        "componente": componente_rep,
                        "accion": accion_rep or "Sin detallar",
                        "foto_url": foto_url,
                    }
                    supabase.table("reportes_fallas").insert(nuevo_registro).execute()
                    st.success("✅ Reporte guardado en Supabase. Ya alimenta la memoria de la app.")
                except Exception as e:
                    st.error(f"Error al guardar en Supabase: {e}")

        texto_reporte = (
            f"*REPORTE TÉCNICO - GRÚA TORRE*\n"
            f"📅 Fecha: {fecha}\n"
            f"🏗️ Equipo: {db.INFO_MAQUINA['marca']} {db.INFO_MAQUINA['modelo']} (Serie {db.INFO_MAQUINA['serie']})\n"
            f"📍 Obra: {obra or 'No especificada'}\n"
            f"👷 Técnico: {tecnico or 'No especificado'}\n"
            f"⚠️ Falla: {falla_rep}\n"
            f"🔩 Componente: {componente_rep}\n"
            f"🛠️ Acción / Diagnóstico: {accion_rep or 'Pendiente de detallar'}"
        )
        if foto_url:
            texto_reporte += f"\n📷 Evidencia: {foto_url}"

        st.text_area("Copia este texto y pégalo en WhatsApp:", value=texto_reporte, height=230)

# ==========================================
# PESTAÑA 5: HISTORIAL Y EXPORTACIÓN EXCEL
# ==========================================
with tab5:
    st.subheader("Historial de Fallas en Campo")
    if not reportes_historicos:
        st.info("Todavía no hay reportes guardados en la base de datos.")
    else:
        # Botón para descargar en CSV (abre directo en Excel)
        buffer = io.StringIO()
        campos = ["fecha_local", "obra", "tecnico", "sintoma", "componente", "accion", "foto_url"]
        writer = csv.DictWriter(buffer, fieldnames=campos, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(reportes_historicos)

        st.download_button(
            label="📥 Descargar historial para Excel (.csv)",
            data=buffer.getvalue().encode("utf-8-sig"),
            file_name="historial_fallas_comansa.csv",
            mime="text/csv",
        )

        filtro_hist = st.text_input("Buscar en el historial (obra, técnico, sigla o palabra):").strip().lower()

        for r in reportes_historicos:
            texto_fila = f"{r.get('obra','')} {r.get('tecnico','')} {r.get('sintoma','')} {r.get('componente','')} {r.get('accion','')}".lower()
            if filtro_hist == "" or filtro_hist in texto_fila:
                with st.container(border=True):
                    st.markdown(f"**{r.get('fecha_local', '')}** | 📍 {r.get('obra', '')} | 🔩 `{r.get('componente', '')}`")
                    st.caption(f"Síntoma: {r.get('sintoma', '')} | Técnico: {r.get('tecnico', '')}")
                    st.write(r.get("accion", ""))
                    if r.get("foto_url"):
                        st.image(r["foto_url"], width=300)
