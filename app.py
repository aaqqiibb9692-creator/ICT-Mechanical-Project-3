import streamlit as st
import pandas as pd

# =====================================
# PAGE CONFIGURATION
# =====================================
st.set_page_config(
    page_title="MECH-X Engineering Calculator",
    page_icon="⚙️",
    layout="wide"
)

# =====================================
# CUSTOM PROFESSIONAL CSS
# =====================================
st.markdown("""
<style>

/* Main Background */
.stApp {
    background: linear-gradient(to right, #0f172a, #111827);
    color: white;
}

/* Title */
.main-title {
    font-size: 50px;
    font-weight: bold;
    text-align: center;
    color: #38bdf8;
    margin-top: -20px;
}

/* Subtitle */
.sub-title {
    text-align: center;
    color: #cbd5e1;
    font-size: 20px;
    margin-bottom: 30px;
}

/* Glass Cards */
.card {
    background: rgba(255,255,255,0.05);
    padding: 20px;
    border-radius: 20px;
    backdrop-filter: blur(10px);
    border: 1px solid rgba(255,255,255,0.1);
    box-shadow: 0px 0px 15px rgba(56,189,248,0.3);
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #020617;
}

/* Metric Cards */
div[data-testid="metric-container"] {
    background-color: rgba(255,255,255,0.06);
    border: 1px solid #38bdf8;
    padding: 15px;
    border-radius: 15px;
    box-shadow: 0px 0px 10px rgba(56,189,248,0.3);
}

/* Footer */
.footer {
    text-align: center;
    color: #94a3b8;
    margin-top: 40px;
    font-size: 15px;
}

</style>
""", unsafe_allow_html=True)

# =====================================
# TOP HEADER WITH LOGOS
# =====================================
col1, col2, col3 = st.columns([1,2,1])

with col1:
    st.image("me_logo.png", width=120)

with col2:
    st.markdown('<p class="main-title">⚙️ MECH-X Engineering Calculator</p>', unsafe_allow_html=True)
    st.markdown('<p class="sub-title">Professional Mechanical Engineering Toolkit</p>', unsafe_allow_html=True)

with col3:
    st.image("uet_logo.png", width=120)

# =====================================
# STUDENT INFO
# =====================================
st.markdown("""
<div class="card">
<h3>👨‍🎓 Student Information</h3>
<h4>Name: Muhammad aqib</h4>
<h4>Roll Number: 25-ME-103</h4>
</div>
""", unsafe_allow_html=True)

st.write("")

# =====================================
# SIDEBAR
# =====================================
st.sidebar.title("🔧 Engineering Tools")

tool = st.sidebar.selectbox(
    "Choose Calculator",
    [
        "📏 Length Converter",
        "💪 Force Converter",
        "🧪 Pressure Converter",
        "🌡️ Temperature Converter",
        "🧱 Material Density Checker"
    ]
)

# =====================================
# LENGTH CONVERTER
# =====================================
if tool == "📏 Length Converter":

    st.header("📏 Length Converter")

    meter = st.number_input("Enter Length (Meters)", value=1.0)

    cm = meter * 100
    mm = meter * 1000
    inch = meter * 39.3701
    feet = meter * 3.28084

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Centimeters", f"{cm:.2f} cm")
    c2.metric("Millimeters", f"{mm:.2f} mm")
    c3.metric("Inches", f"{inch:.2f} in")
    c4.metric("Feet", f"{feet:.2f} ft")

# =====================================
# FORCE CONVERTER
# =====================================
elif tool == "💪 Force Converter":

    st.header("💪 Force Converter")

    newton = st.number_input("Enter Force (Newton)", value=1.0)

    kn = newton / 1000
    lbf = newton * 0.224809
    dyne = newton * 100000

    c1, c2, c3 = st.columns(3)

    c1.metric("Kilonewton", f"{kn:.4f} kN")
    c2.metric("Pound Force", f"{lbf:.4f} lbf")
    c3.metric("Dyne", f"{dyne:.2f} dyne")

# =====================================
# PRESSURE CONVERTER
# =====================================
elif tool == "🧪 Pressure Converter":

    st.header("🧪 Pressure Converter")

    pascal = st.number_input("Enter Pressure (Pascal)", value=1.0)

    kpa = pascal / 1000
    bar = pascal / 100000
    atm = pascal / 101325

    c1, c2, c3 = st.columns(3)

    c1.metric("kPa", f"{kpa:.5f}")
    c2.metric("Bar", f"{bar:.6f}")
    c3.metric("Atmosphere", f"{atm:.6f}")

# =====================================
# TEMPERATURE CONVERTER
# =====================================
elif tool == "🌡️ Temperature Converter":

    st.header("🌡️ Temperature Converter")

    celsius = st.number_input("Enter Temperature (°C)", value=25.0)

    fahrenheit = (celsius * 9/5) + 32
    kelvin = celsius + 273.15

    c1, c2 = st.columns(2)

    c1.metric("Fahrenheit", f"{fahrenheit:.2f} °F")
    c2.metric("Kelvin", f"{kelvin:.2f} K")

# =====================================
# MATERIAL DENSITY CHECKER
# =====================================
elif tool == "🧱 Material Density Checker":

    st.header("🧱 Material Density Checker")

    materials = {
        "Steel": 7850,
        "Aluminum": 2700,
        "Copper": 8960,
        "Titanium": 4500,
        "Brass": 8500,
        "Concrete": 2400,
        "Wood": 700
    }

    material = st.selectbox("Select Material", list(materials.keys()))

    density = materials[material]

    st.success(f"Density of {material}: {density} kg/m³")

    volume = st.slider("Select Volume (m³)", 0.1, 20.0, 1.0)

    mass = density * volume

    st.metric("Calculated Mass", f"{mass:.2f} kg")

    # Density Table
    st.subheader("📊 Material Density Database")

    df = pd.DataFrame({
        "Material": list(materials.keys()),
        "Density (kg/m³)": list(materials.values())
    })

    st.dataframe(df, use_container_width=True)

# =====================================
# FOOTER
# =====================================
st.markdown("""
<div class="footer">
⚡ Developed Using Streamlit Cloud & GitHub <br>
Department of Mechanical Engineering <br>
University of Engineering & Technology Taxila
</div>
""", unsafe_allow_html=True)
