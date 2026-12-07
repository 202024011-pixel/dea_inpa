import streamlit as st
import numpy as np
import sympy as sp
import matplotlib.pyplot as plt
import plotly.graph_objects as go
from scipy import integrate

# Konfigurasi Halaman
st.set_page_config(
    page_title="Smart Calculus with Python",
    page_icon="📐",
    layout="wide"
)

# Styling ringan bernuansa lembut & bersih
st.markdown("""
    <style>
    .main {background-color: #FAF8F5;}
    .stButton>button {
        background-color: #6B8E78;
        color: white;
        border-radius: 8px;
    }
    </style>
""", unsafe_allow_html=True)

# Daftar 15 Menu Wajib Sesuai Panduan TAS
menu_list = [
    "1. Home",
    "2. Learning Materials",
    "3. Mathematical Equations",
    "4. Worked Examples",
    "5. Function Explorer",
    "6. Interactive Visualization (2D & 3D)",
    "7. Calculus Simulator",
    "8. Parameter Exploration",
    "9. Numerical Laboratory",
    "10. Python Code",
    "11. Real-Life Applications",
    "12. Practice and Quiz",
    "13. Learning Feedback",
    "14. References",
    "15. About Developer"
]

st.sidebar.title("📐 Smart Calculus")
st.sidebar.caption("Interactive Learning Dashboard")
pilihan = st.sidebar.selectbox("Navigasi Menu:", menu_list)

x = sp.Symbol('x')

# ================= 1. HOME =================
if pilihan == "1. Home":
    st.title("🎓 Smart Calculus with Python")
    st.subheader("Media Pembelajaran Interaktif Kalkulus Berbasis Komputasi")
    st.write("""
    Selamat datang di dashboard pembelajaran **Smart Calculus with Python**. 
    Aplikasi ini dirancang untuk membantu memahami konsep Kalkulus secara visual, analitik, 
    dan numerik menggunakan bahasa pemrograman Python.
    """)
    
    col1, col2, col3 = st.columns(3)
    col1.info("**5 Bagian Utama**\n\nDasar Kalkulus, Turunan, Integral, Multivariabel, hingga Persamaan Diferensial.")
    col2.success("**Visualisasi Interaktif**\n\nEksplorasi grafik 2D dan permukaan 3D secara real-time.")
    col3.warning("**Simulasi & Evaluasi**\n\nUji rumus secara langsung, laboratorium numerik, dan kuis mandiri.")

# ================= 2. LEARNING MATERIALS =================
elif pilihan == "2. Learning Materials":
    st.title("📚 Learning Materials")
    bab = st.selectbox("Pilih Bagian Materi:", [
        "Bagian I: Dasar-Dasar Kalkulus (Fungsi & Limit)",
        "Bagian II: Kalkulus Diferensial (Turunan & Aplikasi)",
        "Bagian III: Kalkulus Integral (Tentu, Tak Tentu & Teknik Integrasi)",
        "Bagian IV: Kalkulus Multivariabel & Vektor",
        "Bagian V: Pengantar Persamaan Diferensial"
    ])
    
    if "Bagian I" in bab:
        st.header("Bagian I: Fungsi, Limit, dan Kekontinuan")
        st.write("""
        - **Fungsi Real:** Pemetaan dari himpunan domain ke kodomain $f: A \\to B$.
        - **Limit Fungsi:** Perilaku nilai $f(x)$ saat $x$ mendekati suatu titik $c$.
        - **Kekontinuan:** Fungsi kontinu di $x = c$ jika $\\lim_{x \\to c} f(x) = f(c)$.
        """)
    elif "Bagian II" in bab:
        st.header("Bagian II: Turunan dan Aplikasinya")
        st.write("""
        - **Definisi Turunan:** Laju perubahan sesaat suatu fungsi terhadap variabel bebasnya.
        - **Aturan Rantai & Implisit:** Teknik menurunkan fungsi komposisi dan persamaan implisit.
        - **Optimasi:** Menentukan nilai maksimum dan minimum lokal/global menggunakan uji turunan pertama dan kedua.
        """)
    elif "Bagian III" in bab:
        st.header("Bagian III: Kalkulus Integral")
        st.write("""
        - **Integral Tak Tentu:** Antiturunan dari suatu fungsi kontinu.
        - **Integral Tentu & Teorema Dasar Kalkulus:** Menghitung luas daerah di bawah kurva.
        - **Teknik Integrasi:** Substitusi, integral parsial, dan pecahan parsial.
        """)
    elif "Bagian IV" in bab:
        st.header("Bagian IV: Kalkulus Multivariabel")
        st.write("""
        - **Fungsi Dua Variabel:** Permukaan dalam ruang tiga dimensi $z = f(x, y)$.
        - **Turunan Parsial & Gradien:** Laju perubahan terhadap salah satu variabel dengan variabel lain dianggap konstan.
        - **Integral Lipat:** Menghitung volume benda pejal di bawah permukaan.
        """)
    else:
        st.header("Bagian V: Persamaan Diferensial")
        st.write("""
        - **Persamaan Diferensial Biasa (PDB):** Persamaan yang memuat turunan dari satu variabel tak bebas.
        - **Metode Pemisahan Variabel & Faktor Integrasi:** Menyelesaikan PDB orde satu.
        - **Pemodelan Dinamis:** Pertumbuhan populasi, peluruhan radioaktif, dan hukum pendinginan Newton.
        """)

# ================= 3. MATHEMATICAL EQUATIONS =================
elif pilihan == "3. Mathematical Equations":
    st.title("∑ Mathematical Equations")
    st.write("Kumpulan rumus fundamental Kalkulus:")
    
    st.markdown("**1. Definisi Limit & Turunan**")
    st.latex(r"\lim_{x \to c} f(x) = L \iff \forall \varepsilon > 0, \exists \delta > 0 \text{ s.t. } 0 < |x - c| < \delta \implies |f(x) - L| < \varepsilon")
    st.latex(r"f'(x) = \lim_{h \to 0} \frac{f(x+h) - f(x)}{h}")
    
    st.markdown("**2. Teorema Dasar Kalkulus**")
    st.latex(r"\int_{a}^{b} f(x)\,dx = F(b) - F(a), \quad \text{dengan } F'(x) = f(x)")
    
    st.markdown("**3. Turunan Parsial & Gradien**")
    st.latex(r"\nabla f(x,y) = \left( \frac{\partial f}{\partial x}, \frac{\partial f}{\partial y} \right)")
    
    st.markdown("**4. Deret Taylor**")
    st.latex(r"f(x) = \sum_{n=0}^{\infty} \frac{f^{(n)}(a)}{n!}(x - a)^n")

# ================= 4. WORKED EXAMPLES =================
elif pilihan == "4. Worked Examples":
    st.title("📝 Worked Examples")
    contoh = st.radio("Pilih Studi Kasus Pembahasan:", [
        "Contoh 1: Limit Bentuk Tak Tentu",
        "Contoh 2: Turunan & Garis Singgung Kurva",
        "Contoh 3: Luas Daerah dengan Integral Tentu"
    ])
    
    if "Contoh 1" in contoh:
        st.subheader("Hitunglah nilai dari:")
        st.latex(r"\lim_{x \to 2} \frac{x^2 - 4}{x - 2}")
        st.write("**Langkah Penyelesaian:**")
        st.write("1. Substitusi langsung menghasilkan bentuk tak tentu $0/0$.")
        st.write("2. Faktorkan pembilang: $x^2 - 4 = (x - 2)(x + 2)$.")
        st.write("3. Sederhanakan faktor $(x - 2)$ untuk $x \\neq 2$, sehingga tersisa $\\lim_{x \\to 2} (x + 2) = 4$.")
    elif "Contoh 2" in contoh:
        st.subheader("Tentukan gradien garis singgung kurva $f(x) = x^3 - 3x + 1$ di titik $x = 2$.")
        st.write("**Langkah Penyelesaian:**")
        st.write("1. Cari turunan pertama: $f'(x) = 3x^2 - 3$.")
        st.write("2. Substitusikan $x = 2$: $m = f'(2) = 3(2)^2 - 3 = 12 - 3 = 9$.")
    else:
        st.subheader("Hitung luas daerah di bawah kurva $f(x) = x^2$ pada selang $[0, 3]$.")
        st.write("**Langkah Penyelesaian:**")
        st.latex(r"L = \int_{0}^{3} x^2\,dx = \left[ \frac{1}{3}x^3 \right]_{0}^{3} = \frac{27}{3} - 0 = 9 \text{ satuan luas}")

# ================= 5. FUNCTION EXPLORER =================
elif pilihan == "5. Function Explorer":
    st.title("🔍 Function Explorer")
    expr_str = st.text_input("Masukkan fungsi f(x) dalam sintaks Python:", "x**3 - 4*x")
    col1, col2 = st.columns(2)
    x_min = col1.number_input("Batas bawah x:", value=-5.0)
    x_max = col2.number_input("Batas atas x:", value=5.0)
    
    try:
        expr = sp.sympify(expr_str)
        turunan1 = sp.diff(expr, x)
        turunan2 = sp.diff(turunan1, x)
        integral_tak_tentu = sp.integrate(expr, x)
        
        st.write("**Analisis Simbolik Otomatis:**")
        st.latex(f"f(x) = {sp.latex(expr)}")
        st.latex(f"f'(x) = {sp.latex(turunan1)}")
        st.latex(f"f''(x) = {sp.latex(turunan2)}")
        st.latex(f"\\int f(x)\\,dx = {sp.latex(integral_tak_tentu)} + C")
        
        f_num = sp.lambdify(x, expr, "numpy")
        xs = np.linspace(x_min, x_max, 400)
        ys = f_num(xs)
        
        fig, ax = plt.subplots(figsize=(8, 4))
        ax.plot(xs, ys, color="#4A7C59", linewidth=2, label=f"f(x) = {expr_str}")
        ax.axhline(0, color="black", linewidth=0.8)
        ax.axvline(0, color="black", linewidth=0.8)
        ax.grid(True, linestyle="--", alpha=0.5)
        ax.legend()
        st.pyplot(fig)
    except Exception as e:
        st.error(f"Format fungsi tidak valid. Gunakan tanda * untuk perkalian, misalnya 2*x. Detail: {e}")

# ================= 6. INTERACTIVE VISUALIZATION (2D & 3D) =================
elif pilihan == "6. Interactive Visualization (2D & 3D)":
    st.title("📊 Interactive Visualization (2D & 3D)")
    tab2d, tab3d = st.tabs(["Grafik 2D Interaktif", "Permukaan 3D Multivariabel"])
    
    with tab2d:
        f_input = st.text_input("Fungsi 2D f(x):", "sin(x) + 0.5*cos(2*x)")
        try:
            expr2d = sp.sympify(f_input)
            f2d = sp.lambdify(x, expr2d, "numpy")
            xs = np.linspace(-10, 10, 500)
            fig2d = go.Figure()
            fig2d.add_trace(go.Scatter(x=xs, y=f2d(xs), mode='lines', name=f_input, line=dict(color='#6B8E78', width=3)))
            fig2d.update_layout(title="Visualisasi Kurva 2D (Zoom & Geser)", xaxis_title="x", yaxis_title="f(x)")
            st.plotly_chart(fig2d, use_container_width=True)
        except Exception as e:
            st.error(f"Kesalahan ekspresi 2D: {e}")
            
    with tab3d:
        jenis_3d = st.selectbox("Pilih Permukaan 3D z = f(x, y):", [
            "Paraboloida: x^2 + y^2",
            "Pelana Kuda (Saddle): x^2 - y^2",
            "Gelombang: sin(x) * cos(y)"
        ])
        grid = np.linspace(-3, 3, 60)
        X, Y = np.meshgrid(grid, grid)
        if "Paraboloida" in jenis_3d:
            Z = X**2 + Y**2
        elif "Pelana" in jenis_3d:
            Z = X**2 - Y**2
        else:
            Z = np.sin(X) * np.cos(Y)
            
        fig3d = go.Figure(data=[go.Surface(z=Z, x=X, y=Y, colorscale='Viridis')])
        fig3d.update_layout(title=f"Permukaan 3D: {jenis_3d}", height=500)
        st.plotly_chart(fig3d, use_container_width=True)

# ================= 7. CALCULUS SIMULATOR =================
elif pilihan == "7. Calculus Simulator":
    st.title("⚙️ Calculus Simulator")
    operasi = st.selectbox("Pilih Operasi Kalkulus:", ["Limit", "Turunan", "Integral Tentu"])
    fungsi_sim = st.text_input("Masukkan fungsi f(x):", "x**2 + 3*x - 2")
    
    try:
        expr_sim = sp.sympify(fungsi_sim)
        if operasi == "Limit":
            titik = st.number_input("x mendekati:", value=2.0)
            hasil = sp.limit(expr_sim, x, titik)
            st.success(f"Hasil Limit saat x → {titik} adalah: {hasil}")
        elif operasi == "Turunan":
            orde = st.slider("Orde turunan ke-:", 1, 4, 1)
            hasil = sp.diff(expr_sim, x, orde)
            st.latex(f"\\frac{{d^{orde}}}{{dx^{orde}}}({sp.latex(expr_sim)}) = {sp.latex(hasil)}")
        else:
            c1, c2 = st.columns(2)
            a = c1.number_input("Batas bawah (a):", value=0.0)
            b = c2.number_input("Batas atas (b):", value=3.0)
            hasil = sp.integrate(expr_sim, (x, a, b))
            st.success(f"Nilai Integral Tentu dari {a} sampai {b} = {float(hasil):.4f}")
    except Exception as e:
        st.error(f"Error perhitungan: {e}")

# ================= 8. PARAMETER EXPLORATION =================
elif pilihan == "8. Parameter Exploration":
    st.title("🎚️ Parameter Exploration")
    st.write("Eksplorasi pengaruh koefisien $a$, $b$, dan $c$ pada fungsi kuadrat & trigonometri.")
    
    tipe = st.radio("Model Fungsi:", ["Kuadrat: f(x) = a·x² + b·x + c", "Sinusoidal: f(x) = a·sin(b·x + c)"])
    col1, col2, col3 = st.columns(3)
    a = col1.slider("Parameter a:", -5.0, 5.0, 1.0, 0.1)
    b = col2.slider("Parameter b:", -5.0, 5.0, 1.0, 0.1)
    c = col3.slider("Parameter c:", -5.0, 5.0, 0.0, 0.1)
    
    xs = np.linspace(-6, 6, 400)
    if "Kuadrat" in tipe:
        ys = a * xs**2 + b * xs + c
        judul = f"f(x) = {a}x² + {b}x + {c}"
    else:
        ys = a * np.sin(b * xs + c)
        judul = f"f(x) = {a}·sin({b}x + {c})"
        
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(xs, ys, color="#B56576", linewidth=2.5)
    ax.axhline(0, color="black", linewidth=0.8)
    ax.axvline(0, color="black", linewidth=0.8)
    ax.set_ylim(-15, 15)
    ax.set_title(judul)
    ax.grid(True, alpha=0.4)
    st.pyplot(fig)

# ================= 9. NUMERICAL LABORATORY =================
elif pilihan == "9. Numerical Laboratory":
    st.title("🧪 Numerical Laboratory")
    st.write("Perbandingan Integrasi Numerik (Jumlah Riemann & Metode Simpson) dengan Nilai Eksak.")
    
    f_num_str = st.text_input("Fungsi f(x):", "exp(-x**2)")
    col1, col2, col3 = st.columns(3)
    a_num = col1.number_input("Batas bawah a:", value=0.0)
    b_num = col2.number_input("Batas atas b:", value=2.0)
    n_partisi = col3.slider("Jumlah partisi (n):", 4, 100, 10, step=2)
    
    try:
        expr_num = sp.sympify(f_num_str)
        f_call = sp.lambdify(x, expr_num, "numpy")
        
        xs = np.linspace(a_num, b_num, n_partisi + 1)
        ys = f_call(xs)
        dx = (b_num - a_num) / n_partisi
        
        riemann_kiri = np.sum(ys[:-1]) * dx
        trapesium = np.trapezoid(ys, xs)
        eksak, _ = integrate.quad(f_call, a_num, b_num)
        
        st.metric("Nilai Eksak (SciPy Quad)", f"{eksak:.6f}")
        c1, c2 = st.columns(2)
        c1.metric("Riemann Kiri", f"{riemann_kiri:.6f}", delta=f"Galat: {abs(eksak - riemann_kiri):.6f}")
        c2.metric("Aturan Trapesium", f"{trapesium:.6f}", delta=f"Galat: {abs(eksak - trapesium):.6f}")
        
        fig, ax = plt.subplots(figsize=(8, 3.5))
        x_smooth = np.linspace(a_num, b_num, 200)
        ax.plot(x_smooth, f_call(x_smooth), 'k-', label='Kurva f(x)')
        ax.bar(xs[:-1], ys[:-1], width=dx, align='edge', alpha=0.35, color='#6B8E78', edgecolor='black', label='Partisi Riemann')
        ax.legend()
        st.pyplot(fig)
    except Exception as e:
        st.error(f"Kesalahan input numerik: {e}")

# ================= 10. PYTHON CODE =================
elif pilihan == "10. Python Code":
    st.title("💻 Python Code Repository")
    st.write("Cuplikan kode Python yang digunakan untuk komputasi simbolik dan numerik dalam buku:")
    
    st.subheader("1. Komputasi Limit, Turunan, dan Integral dengan SymPy")
    st.code("""
import sympy as sp

x = sp.Symbol('x')
f = x**3 - 6*x**2 + 9*x + 1

# Limit, Turunan, dan Integral
lim_val = sp.limit(f, x, 2)
df = sp.diff(f, x)
int_f = sp.integrate(f, (x, 0, 3))

print("Limit:", lim_val)
print("Turunan:", df)
print("Integral Tentu:", int_f)
    """, language="python")
    
    st.subheader("2. Integrasi Numerik & Visualisasi Kurva")
    st.code("""
import numpy as np
from scipy import integrate
import matplotlib.pyplot as plt

f = lambda x: np.sin(x) * np.exp(-0.2*x)
hasil, galat = integrate.quad(f, 0, 10)

x_vals = np.linspace(0, 10, 300)
plt.plot(x_vals, f(x_vals))
plt.fill_between(x_vals, f(x_vals), alpha=0.3)
plt.title(f"Luas Daerah = {hasil:.4f}")
plt.show()
    """, language="python")

# ================= 11. REAL-LIFE APPLICATIONS =================
elif pilihan == "11. Real-Life Applications":
    st.title("🌍 Real-Life Applications")
    aplikasi = st.selectbox("Pilih Bidang Penerapan:", [
        "Ekonomi: Optimasi Keuntungan Produksi",
        "Fisika: Gerak Peluru & Kecepatan Sesaat",
        "Biologi: Model Pertumbuhan Populasi"
    ])
    
    if "Ekonomi" in aplikasi:
        st.subheader("Simulasi Keuntungan Maksimum")
        st.write("Misalkan fungsi pendapatan $R(q) = 50q - 0.5q^2$ dan biaya $C(q) = 10q + 100$, dengan $q$ adalah jumlah unit produksi.")
        q = st.slider("Jumlah Unit Produksi (q):", 0, 80, 40)
        profit = (50*q - 0.5*q**2) - (10*q + 100)
        st.info(f"Keuntungan saat memproduksi **{q} unit** adalah **Rp {profit:,.2f}** (Maksimum tercapai saat $q = 40$ unit).")
    elif "Fisika" in aplikasi:
        st.subheader("Ketinggian Benda yang Dilempar Vertikal")
        st.write("Persamaan posisi $h(t) = v_0 t - \\frac{1}{2} g t^2$, dengan $v_0 = 30\\text{ m/s}$ dan $g = 9.8\\text{ m/s}^2$.")
        t = st.slider("Waktu (detik):", 0.0, 6.1, 2.0)
        h = 30*t - 0.5*9.8*t**2
        v = 30 - 9.8*t
        st.write(f"- Ketinggian saat $t = {t}$ detik: **{max(0, h):.2f} meter**")
        st.write(f"- Kecepatan sesaat $h'(t)$: **{v:.2f} m/s**")
    else:
        st.subheader("Pertumbuhan Eksponensial Bakteri")
        st.write("Model $P(t) = P_0 e^{rt}$ dengan populasi awal $P_0 = 100$ dan laju pertumbuhan $r = 0.25$.")
        jam = st.slider("Waktu pengamatan (jam):", 0, 24, 5)
        pop = 100 * np.exp(0.25 * jam)
        st.success(f"Estimasi populasi setelah {jam} jam adalah **{int(pop)} sel**.")

# ================= 12. PRACTICE AND QUIZ =================
elif pilihan == "12. Practice and Quiz":
    st.title("🎯 Practice and Quiz")
    st.write("Uji pemahaman konsep Kalkulus Anda melalui kuis interaktif berikut:")
    
    q1 = st.radio("1. Nilai dari $\\lim_{x \\to 3} \\frac{x^2 - 9}{x - 3}$ adalah...", ["0", "3", "6", "Tak hingga"])
    q2 = st.radio("2. Turunan pertama dari $f(x) = 4x^3 - 2x + 7$ adalah...", ["12x² - 2", "12x² + 5", "4x² - 2", "12x³ - 2x"])
    q3 = st.radio("3. Hasil dari $\\int_{0}^{2} 3x^2\\,dx$ adalah...", ["6", "8", "12", "24"])
    
    if st.button("Periksa Jawaban"):
        skor = 0
        if q1 == "6": skor += 1
        if q2 == "12x² - 2": skor += 1
        if q3 == "8": skor += 1
        
        st.subheader(f"Skor Anda: {skor} / 3 ({int(skor/3*100)}%)")
        if skor == 3:
            st.balloons()
            st.success("Sempurna! Semua jawaban benar.")
        else:
            st.warning("Masih ada jawaban yang kurang tepat. Coba tinjau kembali bagian Worked Examples!")

# ================= 13. LEARNING FEEDBACK =================
elif pilihan == "13. Learning Feedback":
    st.title("💬 Learning Feedback")
    st.write("Berikan masukan atau evaluasi pengalaman belajar Anda menggunakan aplikasi ini:")
    
    nama = st.text_input("Nama Pengguna:")
    rating = st.slider("Tingkat Kemudahan Penggunaan Aplikasi (1-5):", 1, 5, 5)
    komentar = st.text_area("Saran atau Catatan Pengembangan:")
    
    if st.button("Kirim Feedback"):
        if nama and komentar:
            st.success(f"Terima kasih, {nama}! Feedback Anda (Rating: {rating}/5) telah tercatat.")
        else:
            st.warning("Mohon lengkapi nama dan komentar terlebih dahulu.")

# ================= 14. REFERENCES =================
elif pilihan == "14. References":
    st.title("📖 References")
    st.write("""
    1. Stewart, J. (2020). *Calculus: Early Transcendentals* (9th ed.). Cengage Learning.
    2. Purcell, E. J., Varberg, D., & Rigdon, S. E. (2013). *Calculus* (9th ed.). Pearson.
    3. Meurer, A., et al. (2017). SymPy: symbolic computing in Python. *PeerJ Computer Science*, 3, e103.
    4. Virtanen, P., et al. (2020). SciPy 1.0: fundamental algorithms for scientific computing in Python. *Nature Methods*, 17(3), 261–272.
    5. Streamlit Documentation. (2026). *Build and share data apps*. https://docs.streamlit.io
    """)

# ================= 15. ABOUT DEVELOPER =================
elif pilihan == "15. About Developer":
    st.title("👩‍💻 About Developer")
    st.markdown("""
    ### Profil Pengembang
    - **Nama:** Dea Indah Parwati
    - **NIM:** 202024011
    - **Program Studi:** Pendidikan Matematika (Angkatan 2024)
    - **Institusi:** Universitas Kristen Satya Wacana (UKSW), Salatiga
    - **Mata Kuliah:** Pemrograman Komputer (Tugas Akhir Semester)
    
    ---
    **Tentang Proyek:**
    *Smart Calculus with Python* dikembangkan untuk mengintegrasikan pemahaman konseptual kalkulus 
    dengan visualisasi komputasional interaktif sehingga konsep abstrak dapat dieksplorasi secara langsung.
    """)