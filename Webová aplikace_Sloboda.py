import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
from io import BytesIO
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader

# Titulek aplikace
st.title("Kružnice s nastavitelnými parametry")

# Výchozí hodnoty
default_x = 2.0
default_y = 3.0
default_radius = 4.0
default_points = 50
default_color = "#0000FF"  # Modrá

# Vstupní parametry od uživatele
st.sidebar.header("Nastavení kružnice")

x_center = st.sidebar.number_input("Souřadnice X středu", value=default_x)
y_center = st.sidebar.number_input("Souřadnice Y středu", value=default_y)

radius = st.sidebar.slider("Poloměr kružnice", min_value=0.1, max_value=10.0, value=default_radius, step=0.1)
num_points = st.sidebar.slider("Počet bodů na kružnici", min_value=3, max_value=360, value=default_points, step=1)

color = st.sidebar.color_picker("Barva bodů", default_color)

# Výpočet bodů na kružnici
angles = np.linspace(0, 2 * np.pi, num_points, endpoint=False)
x_points = x_center + radius * np.cos(angles)
y_points = y_center + radius * np.sin(angles)

# Vykreslení grafu
fig, ax = plt.subplots()

# Body na kružnici
ax.scatter(x_points, y_points, color=color, label="Body na kružnici")

# Střed kružnice
ax.plot(x_center, y_center, 'o', color='black', label="Střed")

# Obrys kružnice (čára)
circle = plt.Circle((x_center, y_center), radius, color='gray', fill=False, linestyle='--', linewidth=1)
ax.add_patch(circle)

# Nastavení rozsahu os
padding = radius * 1.2
ax.set_xlim(x_center - padding, x_center + padding)
ax.set_ylim(y_center - padding, y_center + padding)
ax.set_aspect('equal')

# Popisky a legenda
ax.set_title("Kružnice")
ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.grid(True)
ax.legend()

# Zobrazení grafu
st.pyplot(fig)

# -----------------------
# Informace o autorovi
# -----------------------

st.markdown("---")
st.subheader("O autorovi")

st.markdown("""
👤 **Jméno:** Jakub S.  
📍 **Původ:** Vesnice nedaleko Zlína  
🎓 **ZŠ:** Malenovice  
🏫 **SŠ:** Průmyslová škola ve Zlíně  
👨‍👩‍👦‍👦 **Rodina:** brácha, maminka, tatínek, babička a dědeček  
🧑‍💻 **Věk:** 19 let
""")

# -----------------------
# Použité technologie
# -----------------------

st.subheader("Použité technologie")

st.markdown("""
- 🛠 **Visual Studio Code**
- 🐍 **Python**
- 📊 **Streamlit**
- 🎥 **Tutoriály na YouTube**
- 🤖 **Umělá inteligence (AI)**
""")

# ---------------------
# GENEROVÁNÍ PDF
# ---------------------
st.markdown("## 📄 Export do PDF")

if st.button("📥 Vygenerovat PDF"):
    # Uložení obrázku z matplotlib do paměti
    img_buffer = BytesIO()
    fig.savefig(img_buffer, format='png', bbox_inches='tight')
    img_buffer.seek(0)
    image = ImageReader(img_buffer)

    # Vytvoření PDF do paměti
    pdf_buffer = BytesIO()
    c = canvas.Canvas(pdf_buffer, pagesize=A4)
    width, height = A4

    # Nadpis
    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, height - 50, "Parametry kružnice a informace o autorovi")

    # Parametry úlohy
    c.setFont("Helvetica", 12)
    c.drawString(50, height - 90, f"Střed: ({x_center}, {y_center})")
    c.drawString(50, height - 110, f"Poloměr: {radius}")
    c.drawString(50, height - 130, f"Počet bodů: {num_points}")
    c.drawString(50, height - 150, f"Barva bodů: {color}")

    # Autor
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, height - 190, "Autor:")
    c.setFont("Helvetica", 12)
    c.drawString(50, height - 210, "Jméno: Jakub S.")
    c.drawString(50, height - 230, "Věk: 19 let")
    c.drawString(50, height - 250, "Bydliště: Vesnice nedaleko Zlína")
    c.drawString(50, height - 270, "Školy: ZŠ Malenovice, SŠ Průmyslová škola Zlín")
    c.drawString(50, height - 290, "Rodina: brácha, maminka, tatínek, babička a dědeček")

    # Technologie
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, height - 330, "Použité technologie:")
    c.setFont("Helvetica", 12)
    c.drawString(50, height - 350, "- Visual Studio Code")
    c.drawString(50, height - 370, "- Python")
    c.drawString(50, height - 390, "- Streamlit")
    c.drawString(50, height - 410, "- YouTube tutoriály")
    c.drawString(50, height - 430, "- Umělá inteligence (AI)")

    # Obrázek (kružnice)
    c.drawImage(image, 300, height - 450, width=200, preserveAspectRatio=True, mask='auto')

    # Dokončení
    c.showPage()
    c.save()
    pdf_buffer.seek(0)

    # Stažení souboru
    st.download_button(
        label="📄 Stáhnout PDF",
        data=pdf_buffer,
        file_name="kruznice_jakub.pdf",
        mime="application/pdf"
    )




