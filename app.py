import streamlit as st
import docx
from docx.oxml.table import CT_Tbl
from docx.oxml.text.paragraph import CT_P
from docx.table import Table
from docx.text.paragraph import Paragraph
import numpy as np
import sympy as sp
import plotly.graph_objects as go
import re

st.set_page_config(
    page_title="Smart Calculus with Python",
    page_icon="📐",
    layout="wide"
)

# --- FUNGSI MEMBACA FILE WORD SECARA UTUH (TEKS + TABEL KODE) ---
@st.cache_data
def load_word_chapters(file_path):
    doc = docx.Document(file_path)
    chapters = {}
    current_bab = "Pengantar & Orientasi Buku"
    chapters[current_bab] = []

    for child in doc.element.body.iterchildren():
        if isinstance(child, CT_P):
            para = Paragraph(child, doc)
            text = para.text.strip()
            if not text:
                continue
            # Deteksi judul Bab baru (misal: BAB 1, Bab 12, dll.)
            if re.match(r"^(BAB|Bab)\s+\d+", text):
                current_bab = text
                chapters[current_bab] = []
            else:
                chapters[current_bab].append(("text", text, para.style.name))
        elif isinstance(child, CT_Tbl):
            table = Table(child, doc)
            for row in table.rows:
                cell_texts = [cell.text.strip() for cell in row.cells if cell.text.strip()]
                if cell_texts:
                    chapters[current_bab].append(("code", "\n".join(cell_texts), ""))
    return chapters

# --- SIDEBAR NAVIGASI ---
st.sidebar.title("📐 Smart Calculus")
st.sidebar.caption("Interactive Learning Dashboard")

menu = st.sidebar.selectbox(
    "Navigasi Menu:",
    [
        "1. Home",
        "2. Materi Lengkap (Buku & Kode)",
        "3. Visualisasi Interaktif (2D & 3D)",
        "4. Kalkulator Simbolik & Numerik"
    ]
)

# --- HALAMAN 1: HOME ---
if menu == "1. Home":
    st.title("🎓 Smart Calculus with Python")
    st.subheader("Media Pembelajaran Interaktif Kalkulus Berbasis Komputasi")
    st.write(
        "Selamat datang di dashboard pembelajaran **Smart Calculus with Python**. "
        "Aplikasi ini dirancang untuk membantu memahami konsep Kalkulus secara visual, "
        "analitik, dan numerik menggunakan bahasa pemrograman Python."
    )

    col1, col2, col3 = st.columns(3)
    with col1:
        st.info("### 5 Bagian Utama\nDasar Kalkulus, Turunan, Integral, Multivariabel, hingga Persamaan Diferensial.")
    with col2:
        st.success("### Visualisasi Interaktif\nEksplorasi grafik 2D dan permukaan 3D secara real-time.")
    with col3:
        st.warning("### Simulasi & Evaluasi\nUji rumus secara langsung, laboratorium numerik, dan kuis mandiri.")

# --- HALAMAN 2: MATERI LENGKAP DARI WORD ---
elif menu == "2. Materi Lengkap (Buku & Kode)":
    NAMA_FILE_WORD = "TAS PEMKOM DIP.docx"

    try:
        data_bab = load_word_chapters(NAMA_FILE_WORD)
        pilihan_bab = st.sidebar.selectbox("Pilih Bab:", list(data_bab.keys()))

        st.title(pilihan_bab)
        st.divider()

        for tipe, konten, style in data_bab[pilihan_bab]:
            if tipe == "code":
                st.code(konten, language="python")
            else:
                if "Heading" in style:
                    st.subheader(konten)
                else:
                    st.markdown(konten)

    except Exception as e:
        st.error(f"Gagal membaca file `{NAMA_FILE_WORD}`: {e}")

# --- HALAMAN 3: VISUALISASI INTERAKTIF (2D & 3D) ---
elif menu == "3. Visualisasi Interaktif (2D & 3D)":
    st.title("📊 Visualisasi Interaktif Kalkulus")
    tab2d, tab3d = st.tabs(["Grafik 2D & Luas Integral", "Permukaan 3D (Multivariabel)"])

    with tab2d:
        fungsi_str = st.text_input("Masukkan fungsi f(x):", value="x**2 - 2*x + 2")
        col_a, col_b = st.columns(2)
        with col_a:
            a = st.slider("Batas bawah (a):", -5.0, 5.0, 0.0)
        with col_b:
            b = st.slider("Batas atas (b):", -5.0, 10.0, 3.0)

        try:
            x_sym = sp.Symbol("x")
            expr = sp.sympify(fungsi_str)
            f_num = sp.lambdify(x_sym, expr, "numpy")

            x_vals = np.linspace(min(a, b) - 2, max(a, b) + 2, 400)
            y_vals = f_num(x_vals)

            x_fill = np.linspace(a, b, 200)
            y_fill = f_num(x_fill)

            fig = go.Figure()
            fig.add_trace(go.Scatter(x=x_vals, y=y_vals, mode="lines", name=f"f(x) = {fungsi_str}"))
            fig.add_trace(go.Scatter(
                x=np.concatenate([[a], x_fill, [b]]),
                y=np.concatenate([[0], y_fill, [0]]),
                fill="toself",
                fillcolor="rgba(46, 204, 113, 0.3)",
                line=dict(width=0),
                name="Luas Integral"
            ))
            fig.update_layout(template="plotly_dark", xaxis_title="x", yaxis_title="f(x)")
            st.plotly_chart(fig, use_container_width=True)
        except Exception as err:
            st.error(f"Format fungsi tidak valid: {err}")

    with tab3d:
        fungsi_3d = st.text_input("Masukkan fungsi f(x, y):", value="sin(x) * cos(y)")
        try:
            x_s, y_s = sp.symbols("x y")
            expr_3d = sp.sympify(fungsi_3d)
            f_3d = sp.lambdify((x_s, y_s), expr_3d, "numpy")

            grid = np.linspace(-4, 4, 60)
            X, Y = np.meshgrid(grid, grid)
            Z = f_3d(X, Y)

            fig3d = go.Figure(data=[go.Surface(z=Z, x=X, y=Y, colorscale="Viridis")])
            fig3d.update_layout(template="plotly_dark", height=550)
            st.plotly_chart(fig3d, use_container_width=True)
        except Exception as err:
            st.error(f"Format fungsi 3D tidak valid: {err}")

# --- HALAMAN 4: KALKULATOR SIMBOLIK & NUMERIK ---
elif menu == "4. Kalkulator Simbolik & Numerik":
    st.title("🧮 Laboratorium Simbolik (SymPy)")
    ekspresi = st.text_input("Masukkan ekspresi matematika dalam x:", value="x**3 + 3*x**2 - 5*x + 1")

    try:
        x = sp.Symbol("x")
        f = sp.sympify(ekspresi)
        turunan = sp.diff(f, x)
        integral_tak_tentu = sp.integrate(f, x)

        st.markdown("**Fungsi Asli:**")
        st.latex(f"f(x) = {sp.latex(f)}")

        st.markdown("**Turunan Pertama:**")
        st.latex(f"f'(x) = {sp.latex(turunan)}")

        st.markdown("**Integral Tak Tentu:**")
        st.latex(rf"\int f(x)\,dx = {sp.latex(integral_tak_tentu)} + C")
    except Exception as err:
        st.error(f"Terjadi kesalahan parsing: {err}")
