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

# --- FUNGSI MEMBACA & MEMECAH ISI FILE WORD PER BAB ---
@st.cache_data
def load_word_chapters(file_path):
    doc = docx.Document(file_path)
    chapters = {}
    current_bab = "0. Pengantar & Orientasi Buku"
    chapters[current_bab] = []

    for child in doc.element.body.iterchildren():
        if isinstance(child, CT_P):
            para = Paragraph(child, doc)
            text = para.text.strip()
            if not text:
                continue
            # Deteksi judul Bab (Bab 1 sampai Bab 30)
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

# --- SIDEBAR NAVIGASI UTAMA ---
st.sidebar.title("📐 Smart Calculus")
st.sidebar.caption("Interactive Learning Dashboard • Pendidikan Matematika UKSW")

menu = st.sidebar.selectbox(
    "Navigasi Menu Utama:",
    [
        "1. Home",
        "2. Learning Materials (Bab 1 - 30)",
        "3. Function & Parameter Explorer",
        "4. Interactive Visualization (2D & 3D)",
        "5. Calculus Simulator & Numerical Lab",
        "6. Real-Life Applications",
        "7. Practice, Quiz & Feedback",
        "8. References & About Developer"
    ]
)

NAMA_FILE_WORD = "TAS PEMKOM DIP.docx"

# ==============================================================================
# 1. HOME
# ==============================================================================
if menu == "1. Home":
    st.title("🎓 SMART CALCULUS WITH PYTHON")
    st.subheader("From Mathematical Theory to Coding, Visualization, and Interactive Learning")
    st.markdown(
        "Selamat datang di dashboard pembelajaran **Smart Calculus with Python**. "
        "Media pembelajaran interaktif ini mengintegrasikan **30 Bab materi Kalkulus** dari buku modul "
        "dengan komputasi Python (NumPy, SymPy, Plotly) secara visual, analitik, dan numerik[cite: 363, 365]."
    )

    col1, col2, col3 = st.columns(3)
    with col1:
        st.info("### 📚 5 Bagian Utama (Bab 1–30)\nFondasi Komputasi, Kalkulus Diferensial, Kalkulus Integral, Kalkulus Lanjut, hingga Inovasi Pembelajaran[cite: 363, 364].")
    with col2:
        st.success("### 📊 Visualisasi & Simulasi\nEksplorasi grafik 2D, permukaan 3D, limit, turunan, integral, serta perbandingan metode numerik[cite: 365].")
    with col3:
        st.warning("### 🧠 Aplikasi Nyata & Evaluasi\nSimulasi gerak parabola, pertumbuhan populasi, Gradient Descent AI, serta kuis interaktif[cite: 365, 366].")

    st.divider()
    st.markdown("**Identitas Pengembang:** Dea Indah Parwati — Program Studi S1 Pendidikan Matematika, Universitas Kristen Satya Wacana (UKSW).")

# ==============================================================================
# 2. LEARNING MATERIALS (MATERI LENGKAP BAB 1 - 30 DARI WORD)
# ==============================================================================
elif menu == "2. Learning Materials (Bab 1 - 30)":
    try:
        data_bab = load_word_chapters(NAMA_FILE_WORD)
        daftar_bab = list(data_bab.keys())

        pilihan_bab = st.sidebar.selectbox("Pilih Bab (Bab 1 - 30):", daftar_bab)
        filter_tampilan = st.sidebar.radio(
            "Filter Konten Bab:",
            ["Semua Komponen Lengkap", "Hanya Materi & Persamaan", "Hanya Kode Python"]
        )

        st.title(pilihan_bab)
        st.caption("Sumber: Modul Buku Smart Calculus with Python (TAS PEMKOM DIP.docx)")
        st.divider()

        konten_bab = data_bab[pilihan_bab]
        if not konten_bab:
            st.warning("Belum ada konten terbaca pada bab ini.")
        else:
            for tipe, konten, style in konten_bab:
                if filter_tampilan == "Hanya Materi & Persamaan" and tipe == "code":
                    continue
                if filter_tampilan == "Hanya Kode Python" and tipe != "code":
                    continue

                if tipe == "code":
                    st.code(konten, language="python")
                else:
                    if "Heading" in style or re.match(r"^(\d+\.|[A-Z]\.)\s+", konten):
                        st.subheader(konten)
                    else:
                        st.markdown(konten)

    except Exception as e:
        st.error(f"Gagal memuat file `{NAMA_FILE_WORD}`: {e}")

# ==============================================================================
# 3. FUNCTION & PARAMETER EXPLORER
# ==============================================================================
elif menu == "3. Function & Parameter Explorer":
    st.title("🔍 Function & Parameter Explorer")
    st.write("Eksplorasi perilaku fungsi matematika dengan mengubah parameter $a$, $b$, dan $c$ secara real-time[cite: 365].")

    jenis = st.selectbox("Pilih Jenis Fungsi:", ["Polinomial / Kuadrat", "Trigonometri", "Eksponensial & Logaritma"])
    col1, col2, col3 = st.columns(3)
    with col1:
        a = st.slider("Parameter a (Amplitudo / Kelengkungan):", -5.0, 5.0, 1.0, 0.1)
    with col2:
        b = st.slider("Parameter b (Frekuensi / Kemiringan):", -5.0, 5.0, 1.0, 0.1)
    with col3:
        c = st.slider("Parameter c (Pergeseran Vertikal):", -10.0, 10.0, 0.0, 0.5)

    x = np.linspace(-10, 10, 500)
    if jenis == "Polinomial / Kuadrat":
        y = a * x**2 + b * x + c
        rumus = f"f(x) = {a}x^2 + ({b})x + ({c})"
    elif jenis == "Trigonometri":
        y = a * np.sin(b * x) + c
        rumus = f"f(x) = {a}\\sin({b}x) + ({c})"
    else:
        y = a * np.exp(0.3 * b * x) + c
        rumus = f"f(x) = {a}e^{{0.3({b})x}} + ({c})"

    st.latex(rumus)
    fig = go.Figure(go.Scatter(x=x, y=y, mode="lines", line=dict(width=3, color="#00CC96")))
    fig.update_layout(template="plotly_dark", xaxis_title="x", yaxis_title="f(x)", height=450)
    st.plotly_chart(fig, use_container_width=True)

# ==============================================================================
# 4. INTERACTIVE VISUALIZATION (2D & 3D)
# ==============================================================================
elif menu == "4. Interactive Visualization (2D & 3D)":
    st.title("📊 Interactive Visualization (2D & 3D)")
    tab2d, tab3d = st.tabs(["Kurva 2D & Garis Singgung", "Permukaan 3D (Kalkulus Multivariabel)"])

    with tab2d:
        fungsi_2d = st.text_input("Masukkan fungsi f(x):", value="x**3 - 3*x")
        x0 = st.slider("Titik singgung x₀:", -3.0, 3.0, 1.0, 0.1)
        try:
            xs = sp.Symbol("x")
            expr = sp.sympify(fungsi_2d)
            d_expr = sp.diff(expr, xs)
            f_num = sp.lambdify(xs, expr, "numpy")
            df_num = sp.lambdify(xs, d_expr, "numpy")

            x_val = np.linspace(-4, 4, 400)
            y_val = f_num(x_val)
            y0 = float(f_num(x0))
            m = float(df_num(x0))
            tangent = m * (x_val - x0) + y0

            fig = go.Figure()
            fig.add_trace(go.Scatter(x=x_val, y=y_val, name="f(x)"))
            fig.add_trace(go.Scatter(x=x_val, y=tangent, name=f"Garis Singgung (m={m:.2f})", line=dict(dash="dash")))
            fig.add_trace(go.Scatter(x=[x0], y=[y0], mode="markers", marker=dict(size=10, color="red"), name="Titik Singgung"))
            fig.update_layout(template="plotly_dark", height=450)
            st.plotly_chart(fig, use_container_width=True)
        except Exception as e:
            st.error(f"Error fungsi: {e}")

    with tab3d:
        fungsi_3d = st.text_input("Masukkan fungsi f(x, y):", value="sin(x)*cos(y)")
        try:
            xs, ys = sp.symbols("x y")
            expr3d = sp.sympify(fungsi_3d)
            f3d = sp.lambdify((xs, ys), expr3d, "numpy")
            g = np.linspace(-4, 4, 60)
            X, Y = np.meshgrid(g, g)
            Z = f3d(X, Y)
            fig3d = go.Figure(data=[go.Surface(z=Z, x=X, y=Y, colorscale="Viridis")])
            fig3d.update_layout(template="plotly_dark", height=520)
            st.plotly_chart(fig3d, use_container_width=True)
        except Exception as e:
            st.error(f"Error fungsi 3D: {e}")

# ==============================================================================
# 5. CALCULUS SIMULATOR & NUMERICAL LAB
# ==============================================================================
elif menu == "5. Calculus Simulator & Numerical Lab":
    st.title("🧮 Calculus Simulator & Numerical Laboratory")
    tab_sim, tab_num = st.tabs(["Simulasi Analitik & Simbolik", "Perbandingan Metode Integral Numerik"])

    with tab_sim:
        eks = st.text_input("Fungsi f(x):", value="x**2 * exp(x)")
        try:
            x = sp.Symbol("x")
            f = sp.sympify(eks)
            st.latex(f"f(x) = {sp.latex(f)}")
            st.latex(f"f'(x) = {sp.latex(sp.diff(f, x))}")
            st.latex(rf"\int f(x)\,dx = {sp.latex(sp.integrate(f, x))} + C")
        except Exception as e:
            st.error(f"Input tidak valid: {e}")

    with tab_num:
        st.subheader("Analisis Galat: Jumlah Riemann vs Aturan Trapesium vs Simpson")
        n_partisi = st.slider("Jumlah partisi (n):", 4, 100, 10, 2)
        # Integral eksak dari sin(x) pada [0, pi] adalah 2.0
        a_int, b_int = 0.0, np.pi
        eksak = 2.0
        x_grid = np.linspace(a_int, b_int, n_partisi + 1)
        y_grid = np.sin(x_grid)
        dx = (b_int - a_int) / n_partisi

        riemann_kiri = np.sum(y_grid[:-1]) * dx
        trapesium = np.trapezoid(y_grid, x_grid) if hasattr(np, "trapezoid") else np.trapz(y_grid, x_grid)

        col1, col2, col3 = st.columns(3)
        col1.metric("Nilai Eksak ∫sin(x)dx [0,π]", f"{eksak:.6f}")
        col2.metric("Riemann Kiri", f"{riemann_kiri:.6f}", f"Galat: {abs(eksak - riemann_kiri):.6f}")
        col3.metric("Aturan Trapesium", f"{trapesium:.6f}", f"Galat: {abs(eksak - trapesium):.6f}")

# ==============================================================================
# 6. REAL-LIFE APPLICATIONS
# ==============================================================================
elif menu == "6. Real-Life Applications":
    st.title("🌍 Real-Life Applications of Calculus")
    app_choice = st.selectbox(
        "Pilih Studi Kasus:",
        ["1. Gerak Parabola (Kinematika)", "2. Pertumbuhan Populasi (Persamaan Diferensial)", "3. Gradient Descent pada AI"]
    )

    if app_choice == "1. Gerak Parabola (Kinematika)":
        v0 = st.slider("Kecepatan awal v₀ (m/s):", 5, 50, 25)
        sudut = st.slider("Sudut elevasi θ (derajat):", 10, 80, 45)
        g = 9.8
        rad = np.radians(sudut)
        t_total = (2 * v0 * np.sin(rad)) / g
        t = np.linspace(0, t_total, 200)
        x_pos = v0 * np.cos(rad) * t
        y_pos = v0 * np.sin(rad) * t - 0.5 * g * t**2

        st.write(f"**Waktu tempuh:** {t_total:.2f} detik | **Jarak terjauh:** {max(x_pos):.2f} m | **Tinggi maksimum:** {max(y_pos):.2f} m")
        fig = go.Figure(go.Scatter(x=x_pos, y=y_pos, mode="lines", line=dict(width=3)))
        fig.update_layout(template="plotly_dark", xaxis_title="Jarak (m)", yaxis_title="Ketinggian (m)")
        st.plotly_chart(fig, use_container_width=True)

    elif app_choice == "2. Pertumbuhan Populasi (Persamaan Diferensial)":
        P0 = st.number_input("Populasi Awal (P₀):", value=100)
        r = st.slider("Laju Pertumbuhan (r):", 0.01, 0.50, 0.12)
        t = np.linspace(0, 30, 200)
        P = P0 * np.exp(r * t)
        fig = go.Figure(go.Scatter(x=t, y=P, mode="lines"))
        fig.update_layout(template="plotly_dark", xaxis_title="Waktu (t)", yaxis_title="Populasi P(t)")
        st.plotly_chart(fig, use_container_width=True)

    elif app_choice == "3. Gradient Descent pada AI":
        lr = st.slider("Learning Rate (α):", 0.01, 0.9, 0.1)
        steps = st.slider("Jumlah Iterasi:", 5, 40, 15)
        # Minimasi f(w) = w^2 + 2
        w = 4.0
        history_w, history_loss = [w], [w**2 + 2]
        for _ in range(steps):
            grad = 2 * w
            w = w - lr * grad
            history_w.append(w)
            history_loss.append(w**2 + 2)

        w_curve = np.linspace(-4.5, 4.5, 200)
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=w_curve, y=w_curve**2 + 2, name="Loss Function L(w) = w² + 2"))
        fig.add_trace(go.Scatter(x=history_w, y=history_loss, mode="lines+markers", name="Langkah Gradient Descent"))
        fig.update_layout(template="plotly_dark", xaxis_title="Bobot (w)", yaxis_title="Loss L(w)")
        st.plotly_chart(fig, use_container_width=True)

# ==============================================================================
# 7. PRACTICE, QUIZ & LEARNING FEEDBACK
# ==============================================================================
elif menu == "7. Practice, Quiz & Feedback":
    st.title("📝 Practice, Quiz & Learning Feedback")
    st.write("Uji pemahamanmu mengenai konsep turunan, integral, dan implementasi Python:")

    q1 = st.radio("1. Turunan pertama dari $f(x) = 3x^4 - 2x + 7$ adalah:", ["12x³ - 2", "12x³ - 2x", "3x³ - 2"])
    q2 = st.radio("2. Fungsi NumPy yang paling umum digunakan untuk membuat partisi domain kontinu secara seragam adalah:", ["np.linspace()", "np.random.rand()", "np.linalg.inv()"])
    q3 = st.radio("3. Secara geometris, nilai integral tentu $\\int_a^b f(x)\\,dx$ untuk $f(x) \\ge 0$ merepresentasikan:", ["Kemiringan garis singgung", "Luas daerah di bawah kurva pada [a, b]", "Titik belok fungsi"])

    if st.button("Periksa Jawaban & Dapatkan Umpan Balik"):
        skor = 0
        if q1 == "12x³ - 2":
            skor += 1
        if q2 == "np.linspace()":
            skor += 1
        if q3 == "Luas daerah di bawah kurva pada [a, b]":
            skor += 1

        st.subheader(f"Skor Kamu: {skor} / 3")
        if skor == 3:
            st.success("Luar biasa! Pemahaman konsep kalkulus analitik dan komputasi Python-mu sudah sangat kuat.")
        elif skor == 2:
            st.info("Bagus! Sebagian besar konsep sudah dikuasai, periksa kembali satu jawaban yang masih keliru.")
        else:
            st.warning("Terus berlatih! Pelajari kembali materi pada menu Learning Materials (Bab 1 - 30) dan coba simulasi grafiknya.")

# ==============================================================================
# 8. REFERENCES & ABOUT DEVELOPER
# ==============================================================================
elif menu == "8. References & About Developer":
    col_ref, col_dev = st.columns(2)
    with col_ref:
        st.title("📖 References")
        st.markdown("""
        1. Stewart, J. (2015). *Calculus: Early Transcendentals* (8th ed.). Cengage Learning.
        2. Anton, H., Bivens, I., & Davis, S. (2016). *Calculus: Early Transcendentals* (11th ed.). Wiley.
        3. Johansson, R. (2019). *Numerical Python: Scientific Computing and Data Science Applications with Numpy, SciPy and Matplotlib*. Apress.
        4. Meurer, A., et al. (2017). SymPy: symbolic computing in Python. *PeerJ Computer Science*, 3, e103.
        5. Dokumentasi Resmi Streamlit (`https://docs.streamlit.io`).
        """)
    with col_dev:
        st.title("👩‍💻 About Developer")
        st.markdown("""
        * **Nama:** Dea Indah Parwati
        * **Program Studi:** S1 Pendidikan Matematika
        * **Institusi:** Universitas Kristen Satya Wacana (UKSW)
        * **Mata Kuliah:** Pemrograman Komputer (TAS)
        * **Judul Proyek:** *Smart Calculus with Python: From Mathematical Theory to Coding, Visualization, and Interactive Learning*
        """)
