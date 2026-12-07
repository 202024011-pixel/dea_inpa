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
    page_icon="∫",
    layout="wide"
)

NAMA_FILE_WORD = "TAS PEMKOM DIP.docx"

# --- FUNGSI MEMBACA & MEMECAH FILE WORD PER BAB (MULAI BAB 1, TANPA PENGANTAR) ---
@st.cache_data
def load_word_chapters(file_path):
    doc = docx.Document(file_path)
    chapters = {}
    current_bab = None

    for child in doc.element.body.iterchildren():
        if isinstance(child, CT_P):
            para = Paragraph(child, doc)
            text = para.text.strip()
            if not text:
                continue
            if re.match(r"^(BAB|Bab)\s+\d+", text):
                current_bab = text
                chapters[current_bab] = []
            elif current_bab is not None:
                chapters[current_bab].append(("text", text, para.style.name))
        elif isinstance(child, CT_Tbl) and current_bab is not None:
            table = Table(child, doc)
            for row in table.rows:
                cell_texts = [cell.text.strip() for cell in row.cells if cell.text.strip()]
                if cell_texts:
                    chapters[current_bab].append(("code", "\n".join(cell_texts), ""))
    return chapters

def get_bab_number(judul_bab):
    match = re.search(r"\d+", judul_bab)
    return int(match.group()) if match else 0

# --- SIDEBAR NAVIGATION (15 MENU WAJIB TAS) ---
st.sidebar.markdown("## ∫ SMART CALCULUS")
st.sidebar.caption("WITH PYTHON · Digital Learning Platform\nFostering Creative Minority — UKSW")
st.sidebar.markdown("---")

menu = st.sidebar.radio(
    "NAVIGATION",
    [
        "Home",
        "Learning Materials",
        "Mathematical Equations",
        "Worked Examples",
        "Function Explorer",
        "Interactive Visualization",
        "Calculus Simulator",
        "Parameter Exploration",
        "Numerical Laboratory",
        "Python Code",
        "Real-Life Applications",
        "Practice and Quiz",
        "Learning Feedback",
        "References",
        "About Developer"
    ]
)

# Simpan skor kuis di session_state agar terbaca di menu Learning Feedback
if "quiz_score" not in st.session_state:
    st.session_state["quiz_score"] = None
if "quiz_answers" not in st.session_state:
    st.session_state["quiz_answers"] = {}

# ==============================================================================
# 1. HOME
# ==============================================================================
if menu == "Home":
    st.title("🎓 SMART CALCULUS WITH PYTHON")
    st.subheader("From Mathematical Theory to Coding, Visualization, and Interactive Learning")
    st.write(
        "Platform pembelajaran interaktif kalkulus berbasis komputasi Python. "
        "Dirancang untuk menjembatani konsep matematika analitik, algoritma komputasi, "
        "visualisasi grafik 2D/3D, serta penerapan kalkulus dalam kehidupan nyata."
    )

    c1, c2, c3 = st.columns(3)
    with c1:
        st.info("### 📚 5 Bagian & 30 Bab\nMateri terstruktur dari Fondasi Komputasi, Diferensial, Integral, Kalkulus Lanjut, hingga Inovasi Pembelajaran.")
    with c2:
        st.success("### 📊 Visualisasi & Simulasi\nEksplorasi fungsi, garis singgung, luas integral, permukaan 3D, serta laboratorium numerik.")
    with c3:
        st.warning("### 💻 Integrasi Python\nDilengkapi potongan kode Python siap jalankan, studi kasus nyata, serta evaluasi mandiri.")

# ==============================================================================
# 2. LEARNING MATERIALS (5 BAGIAN EXPANDER + PILIH BAB -> MUNCUL MATERI WORD)
# ==============================================================================
elif menu == "Learning Materials":
    st.title("Learning Materials")
    st.write("Materi disusun mengikuti lima bagian dan 30 bab buku *Smart Calculus with Python*. Pilih bagian di bawah ini lalu klik bab yang ingin dipelajari:")

    try:
        data_bab = load_word_chapters(NAMA_FILE_WORD)
        daftar_bab = list(data_bab.keys())

        # Kelompokkan bab ke 5 bagian utama sesuai struktur buku
        bagian_groups = {
            "Bagian I · Fondasi Matematika dan Komputasi (Bab 1 – 5)": [b for b in daftar_bab if 1 <= get_bab_number(b) <= 5],
            "Bagian II · Kalkulus Diferensial (Bab 6 – 11)": [b for b in daftar_bab if 6 <= get_bab_number(b) <= 11],
            "Bagian III · Kalkulus Integral (Bab 12 – 17)": [b for b in daftar_bab if 12 <= get_bab_number(b) <= 17],
            "Bagian IV · Kalkulus Lanjut & Multivariabel (Bab 18 – 24)": [b for b in daftar_bab if 18 <= get_bab_number(b) <= 24],
            "Bagian V · Inovasi Pembelajaran Kalkulus (Bab 25 – 30)": [b for b in daftar_bab if get_bab_number(b) >= 25]
        }

        for nama_bagian, list_bab_bagian in bagian_groups.items():
            with st.expander(nama_bagian, expanded=(nama_bagian.startswith("Bagian I"))):
                if list_bab_bagian:
                    for judul in list_bab_bagian:
                        if st.button(f"📖 {judul}", key=f"btn_{judul}", use_container_width=True):
                            st.session_state["selected_bab"] = judul
                else:
                    st.caption("Bab pada bagian ini belum terdeteksi di dokumen.")

        st.divider()

        # Tampilkan isi materi bab yang dipilih pengguna
        bab_aktif = st.session_state.get("selected_bab", daftar_bab[0] if daftar_bab else None)
        if bab_aktif and bab_aktif in data_bab:
            st.header(bab_aktif)
            for tipe, konten, style in data_bab[bab_aktif]:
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
# 3. MATHEMATICAL EQUATIONS (PILIH KELOMPOK KONSEP -> MUNCUL RUMUS)
# ==============================================================================
elif menu == "Mathematical Equations":
    st.title("Mathematical Equations")
    st.write("Kumpulan rumus dasar yang menjadi landasan eksplorasi kalkulus.")

    kelompok = st.selectbox(
        "Kelompok konsep",
        ["Fungsi dan limit", "Turunan", "Integral", "Deret Taylor", "Multivariabel"]
    )

    if kelompok == "Fungsi dan limit":
        st.subheader("Definisi Limit & Kekontinuan")
        st.latex(r"\lim_{x \to c} f(x) = L \iff \forall \varepsilon > 0, \exists \delta > 0 \text{ sehingga } 0 < |x - c| < \delta \implies |f(x) - L| < \varepsilon")
        st.latex(r"\lim_{x \to 0} \frac{\sin x}{x} = 1, \qquad \lim_{x \to \infty} \left(1 + \frac{1}{x}\right)^x = e")
    elif kelompok == "Turunan":
        st.subheader("Definisi Turunan & Aturan Diferensiasi")
        st.latex(r"f'(x) = \lim_{h \to 0} \frac{f(x+h) - f(x)}{h}")
        st.latex(r"\frac{d}{dx}[u(x)v(x)] = u'(x)v(x) + u(x)v'(x), \qquad \frac{d}{dx}[f(g(x))] = f'(g(x)) \cdot g'(x)")
    elif kelompok == "Integral":
        st.subheader("Jumlah Riemann & Teorema Dasar Kalkulus")
        st.latex(r"\int_a^b f(x)\,dx = \lim_{n \to \infty} \sum_{i=1}^n f(x_i^*) \Delta x, \qquad \Delta x = \frac{b-a}{n}")
        st.latex(r"\int_a^b f(x)\,dx = F(b) - F(a) \quad \text{dengan } F'(x) = f(x)")
    elif kelompok == "Deret Taylor":
        st.subheader("Ekspansi Deret Taylor & Maclaurin")
        st.latex(r"f(x) = \sum_{n=0}^{\infty} \frac{f^{(n)}(a)}{n!}(x - a)^n = f(a) + f'(a)(x-a) + \frac{f''(a)}{2!}(x-a)^2 + \cdots")
    elif kelompok == "Multivariabel":
        st.subheader("Turunan Parsial & Gradien")
        st.latex(r"\frac{\partial f}{\partial x} = \lim_{h \to 0} \frac{f(x+h, y) - f(x, y)}{h}, \qquad \nabla f(x, y) = \left\langle \frac{\partial f}{\partial x}, \frac{\partial f}{\partial y} \right\rangle")

    st.caption("Rumus ditampilkan sebagai ringkasan. Penurunan dan pembahasan lengkap mengikuti bab terkait pada buku.")

# ==============================================================================
# 4. WORKED EXAMPLES
# ==============================================================================
elif menu == "Worked Examples":
    st.title("Worked Examples")
    st.write("Pilih topik untuk melihat contoh soal dan penyelesaian analitis maupun komputasional:")

    topik_contoh = st.selectbox(
        "Pilih Topik Contoh Soal:",
        ["1. Limit & Kekontinuan", "2. Turunan & Garis Singgung", "3. Integral Tentu & Luas Daerah", "4. Turunan Parsial"]
    )

    if topik_contoh == "1. Limit & Kekontinuan":
        st.markdown("**Soal:** Tentukan nilai dari $\\lim_{x \\to 2} \\frac{x^2 - 4}{x - 2}$.")
        st.markdown("**Penyelesaian Analitis:**")
        st.latex(r"\lim_{x \to 2} \frac{x^2 - 4}{x - 2} = \lim_{x \to 2} \frac{(x - 2)(x + 2)}{x - 2} = \lim_{x \to 2} (x + 2) = 4")
    elif topik_contoh == "2. Turunan & Garis Singgung":
        st.markdown("**Soal:** Tentukan gradien garis singgung kurva $f(x) = x^3 - 3x + 1$ di titik $x = 2$.")
        st.latex(r"f'(x) = 3x^2 - 3 \implies m = f'(2) = 3(2)^2 - 3 = 9")
    elif topik_contoh == "3. Integral Tentu & Luas Daerah":
        st.markdown("**Soal:** Hitung luas daerah di bawah kurva $f(x) = 3x^2$ pada interval $[1, 3]$.")
        st.latex(r"\int_1^3 3x^2\,dx = \Big[x^3\Big]_1^3 = 3^3 - 1^3 = 27 - 1 = 26")
    elif topik_contoh == "4. Turunan Parsial":
        st.markdown("**Soal:** Tentukan $\\frac{\\partial f}{\\partial x}$ dan $\\frac{\\partial f}{\\partial y}$ dari $f(x, y) = x^2 y + \\sin(y)$.")
        st.latex(r"\frac{\partial f}{\partial x} = 2xy, \qquad \frac{\partial f}{\partial y} = x^2 + \cos(y)")

# ==============================================================================
# 5. FUNCTION EXPLORER
# ==============================================================================
elif menu == "Function Explorer":
    st.title("Function Explorer")
    fungsi_input = st.text_input("Masukkan ekspresi fungsi f(x):", value="sin(x) + 0.5*x")
    x_min, x_max = st.slider("Rentang domain x:", -20.0, 20.0, (-10.0, 10.0))

    try:
        xs = sp.Symbol("x")
        expr = sp.sympify(fungsi_input)
        f_num = sp.lambdify(xs, expr, "numpy")
        x_vals = np.linspace(x_min, x_max, 500)
        y_vals = f_num(x_vals)

        st.latex(f"f(x) = {sp.latex(expr)}")
        fig = go.Figure(go.Scatter(x=x_vals, y=y_vals, mode="lines", line=dict(width=3)))
        fig.update_layout(xaxis_title="x", yaxis_title="f(x)", height=450)
        st.plotly_chart(fig, use_container_width=True)
    except Exception as e:
        st.error(f"Ekspresi fungsi tidak valid: {e}")

# ==============================================================================
# 6. INTERACTIVE VISUALIZATION
# ==============================================================================
elif menu == "Interactive Visualization":
    st.title("Interactive Visualization (2D & 3D)")
    tab2d, tab3d = st.tabs(["Grafik 2D & Garis Singgung", "Permukaan 3D Multivariabel"])

    with tab2d:
        f_str = st.text_input("Fungsi f(x):", value="x**3 - 3*x")
        x0 = st.slider("Titik singgung x₀:", -3.0, 3.0, 1.0, 0.1)
        try:
            xs = sp.Symbol("x")
            expr = sp.sympify(f_str)
            d_expr = sp.diff(expr, xs)
            f_num = sp.lambdify(xs, expr, "numpy")
            df_num = sp.lambdify(xs, d_expr, "numpy")

            xv = np.linspace(-4, 4, 400)
            yv = f_num(xv)
            y0 = float(f_num(x0))
            m = float(df_num(x0))

            fig = go.Figure()
            fig.add_trace(go.Scatter(x=xv, y=yv, name="f(x)"))
            fig.add_trace(go.Scatter(x=xv, y=m*(xv - x0) + y0, name=f"Garis Singgung (m={m:.2f})", line=dict(dash="dash")))
            fig.add_trace(go.Scatter(x=[x0], y=[y0], mode="markers", marker=dict(size=10, color="red"), name="Titik Singgung"))
            st.plotly_chart(fig, use_container_width=True)
        except Exception as e:
            st.error(f"Error: {e}")

    with tab3d:
        f3_str = st.text_input("Fungsi f(x, y):", value="sin(x)*cos(y)")
        try:
            xs, ys = sp.symbols("x y")
            expr3 = sp.sympify(f3_str)
            f3 = sp.lambdify((xs, ys), expr3, "numpy")
            g = np.linspace(-4, 4, 60)
            X, Y = np.meshgrid(g, g)
            fig3 = go.Figure(data=[go.Surface(z=f3(X, Y), x=X, y=Y, colorscale="Viridis")])
            fig3.update_layout(height=520)
            st.plotly_chart(fig3, use_container_width=True)
        except Exception as e:
            st.error(f"Error: {e}")

# ==============================================================================
# 7. CALCULUS SIMULATOR
# ==============================================================================
elif menu == "Calculus Simulator":
    st.title("Calculus Simulator")
    eks = st.text_input("Masukkan fungsi f(x):", value="x**2 * exp(x)")
    c_lim = st.number_input("Titik pendekatan limit (c):", value=1.0)
    try:
        x = sp.Symbol("x")
        f = sp.sympify(eks)
        st.latex(f"f(x) = {sp.latex(f)}")
        st.latex(rf"\lim_{{x \to {c_lim}}} f(x) = {sp.latex(sp.limit(f, x, c_lim))}")
        st.latex(f"f'(x) = {sp.latex(sp.diff(f, x))}")
        st.latex(rf"\int f(x)\,dx = {sp.latex(sp.integrate(f, x))} + C")
    except Exception as e:
        st.error(f"Input tidak valid: {e}")

# ==============================================================================
# 8. PARAMETER EXPLORATION
# ==============================================================================
elif menu == "Parameter Exploration":
    st.title("Parameter Exploration")
    st.write("Amati pengaruh perubahan parameter $a$, $b$, dan $c$ terhadap bentuk kurva $f(x) = a \\sin(bx) + c$:")
    c1, c2, c3 = st.columns(3)
    a = c1.slider("Amplitudo (a):", -5.0, 5.0, 2.0, 0.1)
    b = c2.slider("Frekuensi (b):", 0.5, 5.0, 1.0, 0.1)
    c = c3.slider("Pergeseran Vertikal (c):", -5.0, 5.0, 0.0, 0.1)

    x = np.linspace(-2*np.pi, 2*np.pi, 500)
    y = a * np.sin(b * x) + c
    st.latex(f"f(x) = {a}\\sin({b}x) + ({c})")
    fig = go.Figure(go.Scatter(x=x, y=y, mode="lines"))
    st.plotly_chart(fig, use_container_width=True)

# ==============================================================================
# 9. NUMERICAL LABORATORY
# ==============================================================================
elif menu == "Numerical Laboratory":
    st.title("Numerical Laboratory")
    st.subheader("Perbandingan Metode Integral Numerik pada ∫ sin(x) dx dari 0 sampai π")
    n = st.slider("Jumlah partisi (n):", 4, 200, 12, 2)
    x_grid = np.linspace(0, np.pi, n + 1)
    y_grid = np.sin(x_grid)
    dx = np.pi / n

    riemann = np.sum(y_grid[:-1]) * dx
    trapz = np.trapezoid(y_grid, x_grid) if hasattr(np, "trapezoid") else np.trapz(y_grid, x_grid)
    eksak = 2.0

    col1, col2, col3 = st.columns(3)
    col1.metric("Nilai Eksak", f"{eksak:.6f}")
    col2.metric("Riemann Kiri", f"{riemann:.6f}", f"Galat: {abs(eksak - riemann):.6f}")
    col3.metric("Aturan Trapesium", f"{trapz:.6f}", f"Galat: {abs(eksak - trapz):.6f}")

# ==============================================================================
# 10. PYTHON CODE (KUMPULAN KODE PYTHON DARI BUKU WORD)
# ==============================================================================
elif menu == "Python Code":
    st.title("Python Code")
    st.write("Pilih bab untuk menampilkan seluruh skrip Python dari buku modul yang siap disalin dan dijalankan:")
    try:
        data_bab = load_word_chapters(NAMA_FILE_WORD)
        bab_kode = st.selectbox("Pilih Bab:", list(data_bab.keys()))
        kode_list = [k for tipe, k, _ in data_bab[bab_kode] if tipe == "code"]
        if kode_list:
            for idx, kode in enumerate(kode_list, 1):
                st.markdown(f"**Program {idx}:**")
                st.code(kode, language="python")
        else:
            st.info("Tidak ada blok tabel kode pada bab ini.")
    except Exception as e:
        st.error(f"Gagal membaca kode: {e}")

# ==============================================================================
# 11. REAL-LIFE APPLICATIONS
# ==============================================================================
elif menu == "Real-Life Applications":
    st.title("Real-Life Applications")
    studi = st.selectbox("Pilih Simulasi Penerapan:", ["Gerak Parabola", "Gradient Descent pada Artificial Intelligence"])

    if studi == "Gerak Parabola":
        v0 = st.slider("Kecepatan awal v₀ (m/s):", 5, 50, 20)
        theta = st.slider("Sudut elevasi θ (derajat):", 10, 80, 45)
        rad = np.radians(theta)
        t_max = (2 * v0 * np.sin(rad)) / 9.8
        t = np.linspace(0, t_max, 200)
        x = v0 * np.cos(rad) * t
        y = v0 * np.sin(rad) * t - 0.5 * 9.8 * t**2
        fig = go.Figure(go.Scatter(x=x, y=y, mode="lines"))
        fig.update_layout(xaxis_title="Jarak (m)", yaxis_title="Ketinggian (m)")
        st.plotly_chart(fig, use_container_width=True)
    else:
        lr = st.slider("Learning Rate (α):", 0.01, 0.8, 0.15)
        w = 4.0
        ws, ls = [w], [w**2]
        for _ in range(15):
            w = w - lr * (2 * w)
            ws.append(w)
            ls.append(w**2)
        wc = np.linspace(-4.5, 4.5, 200)
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=wc, y=wc**2, name="Fungsi Biaya L(w) = w²"))
        fig.add_trace(go.Scatter(x=ws, y=ls, mode="lines+markers", name="Iterasi Gradient Descent"))
        st.plotly_chart(fig, use_container_width=True)

# ==============================================================================
# 12. PRACTICE AND QUIZ
# ==============================================================================
elif menu == "Practice and Quiz":
    st.title("Practice and Quiz")
    q1 = st.radio("1. Turunan pertama dari f(x) = 4x³ - 5x + 2 adalah:", ["12x² - 5", "12x² - 5x", "4x² - 5"])
    q2 = st.radio("2. Nilai dari ∫₀² 3x² dx adalah:", ["6", "8", "12"])
    q3 = st.radio("3. Library Python untuk komputasi simbolik (turunan & integral eksak) adalah:", ["SymPy", "Matplotlib", "Pandas"])

    if st.button("Kirim Jawaban"):
        skor = sum([
            q1 == "12x² - 5",
            q2 == "8",
            q3 == "SymPy"
        ])
        st.session_state["quiz_score"] = skor
        st.session_state["quiz_answers"] = {"q1": q1, "q2": q2, "q3": q3}
        st.success(f"Jawaban tersimpan! Skor kamu: {skor}/3. Buka menu **Learning Feedback** di sidebar untuk melihat umpan balik detail.")

# ==============================================================================
# 13. LEARNING FEEDBACK
# ==============================================================================
elif menu == "Learning Feedback":
    st.title("Learning Feedback")
    skor = st.session_state.get("quiz_score")
    if skor is None:
        st.info("Kamu belum mengerjakan kuis. Silakan kerjakan soal pada menu **Practice and Quiz** terlebih dahulu.")
    else:
        st.subheader(f"Hasil Evaluasi Pembelajaran: {skor} / 3")
        ans = st.session_state["quiz_answers"]
        st.write("1. Turunan polinomial:", "✅ Benar" if ans["q1"] == "12x² - 5" else "❌ Belum tepat — gunakan aturan pangkat d/dx(xⁿ) = n·xⁿ⁻¹.")
        st.write("2. Integral tentu:", "✅ Benar" if ans["q2"] == "8" else "❌ Belum tepat — antiturunan 3x² adalah x³, sehingga 2³ - 0³ = 8.")
        st.write("3. Pustaka simbolik Python:", "✅ Benar" if ans["q3"] == "SymPy" else "❌ Belum tepat — SymPy digunakan untuk manipulasi aljabar dan kalkulus simbolik.")

# ==============================================================================
# 14. REFERENCES
# ==============================================================================
elif menu == "References":
    st.title("References")
    st.markdown("""
    1. Stewart, J. (2015). *Calculus: Early Transcendentals* (8th ed.). Cengage Learning.
    2. Anton, H., Bivens, I., & Davis, S. (2016). *Calculus: Early Transcendentals* (11th ed.). Wiley.
    3. Johansson, R. (2019). *Numerical Python: Scientific Computing and Data Science Applications with Numpy, SciPy and Matplotlib*. Apress.
    4. Meurer, A., et al. (2017). SymPy: symbolic computing in Python. *PeerJ Computer Science*, 3, e103.
    5. Dokumentasi Streamlit (`https://docs.streamlit.io`).
    """)

# ==============================================================================
# 15. ABOUT DEVELOPER
# ==============================================================================
elif menu == "About Developer":
    st.title("About Developer")
    st.markdown("""
    * **Nama Pengembang:** Dea Indah Parwati
    * **Program Studi:** S1 Pendidikan Matematika
    * **Institusi:** Universitas Kristen Satya Wacana (UKSW)
    * **Mata Kuliah:** Tes Akhir Semester (TAS) — Pemrograman Komputer
    * **Judul Proyek:** *Smart Calculus with Python: From Mathematical Theory to Coding, Visualization, and Interactive Learning*
    """)

# --- FOOTER IDENTITAS DI BAGIAN BAWAH ---
st.sidebar.markdown("---")
st.sidebar.caption("SMART CALCULUS WITH PYTHON · Dikembangkan oleh Dea Indah Parwati · Universitas Kristen Satya Wacana")
