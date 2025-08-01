import streamlit as st
import pandas as pd
import numpy as np
import pickle
import joblib
import base64

# Color Palette
COLORS = {
    "olive": "#606c38",
    "dark_green": "#283618",
    "beige": "#fefae0",
    "gold": "#dda15e",
    "terra": "#bc6c25",
    "white": "#fff"
}
def set_custom_style(flat_type_img_b64):
    css = f"""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@600;700&family=Inter:wght@400;600&display=swap');

        html, body, .stApp {{
            background: linear-gradient(rgba(254,250,224,0.72), rgba(254,250,224,0.75)),
                        url("data:image/jpg;base64,{flat_type_img_b64}") center/cover no-repeat fixed !important;
            font-family: 'Inter', sans-serif;
            animation: bgfadein 1.5s;
        }}
        @keyframes bgfadein {{
            0% {{
                background-position: center;
                opacity: 0;
            }}
            60% {{
                opacity: 0.5;
            }}
            100% {{
                opacity: 1;
            }}
        }}
        .main .block-container {{
            background: #fefae0;
            border-radius: 18px;
            box-shadow: 0 4px 32px rgba(96,108,56,0.13);
            padding: 48px 36px 32px 36px;
            margin-bottom: 32px;
            margin-top: 16px;
        }}
        header, .st-emotion-cache-1avcm0n {{
            background-color: #dda15e11 !important;
        }}
        h1, h2, h3, .stTextInput>label, .stSelectbox>label {{
            color: #606c38;
            font-family: 'Montserrat', 'Inter', sans-serif;
            font-weight: 700;
            letter-spacing: 1px;
        }}
        h1 {{
            font-size: 2.35rem;
            color: #283618;
        }}
        .stSidebar {{
            background: #dda15e;
        }}
        .stButton>button {{
            background-color: #606c38;
            color: #fff;
            border-radius: 8px;
            border: 2px solid #28361840;
            font-weight: 600;
            font-size: 1.12rem;
            padding: 0.55rem 1.2rem;
            box-shadow: 0 2px 5px #606c3822;
            transition: 0.2s;
        }}
        .stButton>button:hover {{
            background-color: #bc6c25;
            color: #fff;
            border: 2px solid #283618;
            letter-spacing: .7px;
        }}
        .element-container .stSuccess, .element-container .stError, .stInfo {{
            border-radius: 12px;
            padding: 16px 18px;
            background: #dda15e33;
            color: #283618;
            border: 1.5px solid #606c3899;
        }}
        .stDataFrame, .stTable, .stMarkdown {{
            background: #fffcc !important;
            border-radius: 7px;
            padding-left: 8px;
        }}
        .css-1544g2n, .css-z5fcl4 {{
            background: #dda15e60 !important;
        }}
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)

def get_image_base64(img_path):
    with open(img_path, "rb") as f:
        return base64.b64encode(f.read()).decode()

def flat_type_img_path(flat_type):
    image_paths = {
        "1 ROOM": "images/1-room-apartment1.jpg",
        "2 ROOM": "images/maxresdefault.jpg",
        "3 ROOM": "images/Cover-1-1.avif",
        "4 ROOM": "images/images (3).jpeg",
        "5 ROOM": "images/HDA_0648_Final.jpg",
        "EXECUTIVE": "images/country-living-room-with-vinyl-flooring-and-tv-console.jpeg",
        "MULTI-GENERATION": "images/Japanese-aesthetic-in-an-HDB-flat-living-room-by-D5-Studio-Image-3.jpg"
    }
    return image_paths.get(flat_type, "images/default.jpg")

# Load ML model
model = pickle.load(open("gb_model.pkl", "rb"))
model_columns = joblib.load("model_columns.pkl")

# Sidebar with cool accent background
st.set_page_config(page_title="HDB Resale Price Estimator", layout="centered", page_icon="🏠")
st.sidebar.markdown(f"<span style='color:{COLORS['dark_green']}; font-weight:700; font-size:1.7em;'>🏢 Enter Flat Details</span>", unsafe_allow_html=True)

town = st.sidebar.selectbox("Town", sorted([
    "ANG MO KIO", "BEDOK", "BISHAN", "BUKIT BATOK", "BUKIT MERAH", "BUKIT PANJANG",
    "BUKIT TIMAH", "CENTRAL AREA", "CHOA CHU KANG", "CLEMENTI", "GEYLANG", "HOUGANG",
    "JURONG EAST", "JURONG WEST", "KALLANG/WHAMPOA", "MARINE PARADE", "PASIR RIS",
    "PUNGGOL", "QUEENSTOWN", "SEMBAWANG", "SENGKANG", "SERANGOON", "TAMPINES",
    "TOA PAYOH", "WOODLANDS", "YISHUN"
]))
flat_type = st.sidebar.selectbox("Flat Type", [
    "1 ROOM", "2 ROOM", "3 ROOM", "4 ROOM", "5 ROOM", "EXECUTIVE", "MULTI-GENERATION"
])
floor_area_sqm = st.sidebar.slider("Floor Area (sqm)", 30.0, 200.0, 90.0, step=1.0)
storey_range = st.sidebar.selectbox("Storey Range", [
    "01 TO 03", "04 TO 06", "07 TO 09", "10 TO 12", "13 TO 15", "16 TO 18", "19 TO 21",
    "22 TO 24", "25 TO 27", "28 TO 30", "31 TO 33", "34 TO 36"
])
flat_model = st.sidebar.selectbox("Flat Model", [
    "Improved", "New Generation", "Model A", "Simplified", "Standard", "Maisonette"
])
lease_commence_date = st.sidebar.number_input("Lease Commencement Year", min_value=1966, max_value=2025, value=1998)
year = st.sidebar.number_input("Year of Sale", min_value=2017, max_value=2025, value=2024)
month_num = st.sidebar.number_input("Month of Sale", min_value=1, max_value=12, value=7)

# After user picks flat type, set background image & theme
bg_img_path = flat_type_img_path(flat_type)
bg_img_b64 = get_image_base64(bg_img_path)
set_custom_style(bg_img_b64)

# Title and wholistic intro
st.title("🏠 Singapore HDB Resale Price Estimator")
st.markdown(
    f'<span style="font-size:1.1rem; color:{COLORS["dark_green"]};">Welcome! Predict the cost of your future home here! <br>',
    unsafe_allow_html=True
)

st.markdown(" ")


raw_input = pd.DataFrame([{
    'floor_area_sqm': floor_area_sqm,
    'lease_commence_date': lease_commence_date,
    'year': year,
    'month_num': month_num,
    'flat_type': flat_type,
    'storey_range': storey_range,
    'flat_model': flat_model,
    'town': town
}])

info_emoji = {
    "1 ROOM": "🛌",
    "2 ROOM": "🛏️",
    "3 ROOM": "🚪",
    "4 ROOM": "🚪",
    "5 ROOM": "🏢",
    "EXECUTIVE": "🔑",
    "MULTI-GENERATION": "👨‍👩‍👧‍👦"
}
st.subheader("Review Your Flat Details")
with st.expander(f"{info_emoji[flat_type]} See your selections", expanded=True):
    st.markdown(
        f"""
        <span style="color:{COLORS['dark_green']}; font-size:1.07em;">
        • <b>Town:</b> {town}  
        • <b>Flat Type:</b> {flat_type}  
        • <b>Area:</b> {floor_area_sqm} sqm  
        • <b>Storey:</b> {storey_range}  
        • <b>Model:</b> {flat_model}  
        • <b>Lease Commencement:</b> {lease_commence_date}  
        • <b>Sale:</b> {month_num}/{year} 
        </span>
        """, unsafe_allow_html=True
    )

# Data Preparation
encoded_input = pd.get_dummies(raw_input)
aligned_input = encoded_input.reindex(columns=model_columns, fill_value=0)
if "resale_price" in model_columns:
    model_columns.remove("resale_price")

# Button with gradient and icon
if st.button("🔮 Estimate Resale Price"):
    try:
        prediction = model.predict(aligned_input)[0]
        st.markdown(
    f"""
    <div style="
        background: #606c38;
        border-radius: 15px;
        padding: 22px 24px;
        margin: 18px 0 18px 0;
        box-shadow: 0 2px 14px #28361833;
        display: inline-block;
    ">
      <span style="font-size:1.3em; font-weight:700; color:#dda15e;">
        💰 Estimated Resale Price:&nbsp;
        <span style="color:#fefae0;">
          S${prediction:,.2f}
        </span>
      </span>
    </div>
    """,
    unsafe_allow_html=True
)
        user_notes = {
            "1 ROOM":  "Cozy and compact, ideal for singles or couples.",
            "2 ROOM":  "Versatile small-unit living, popular among newlyweds.",
            "3 ROOM":  "Great for small families—space and value!",
            "4 ROOM":  "Comfort for families; a true Singapore classic.",
            "5 ROOM":  "Spacious, popular with larger/extended families.",
            "EXECUTIVE": "Premium units—generous floor area and privacy.",
            "MULTI-GENERATION": "Spacious living for large or multi-gen families."
        }
        st.markdown(
            f"""
            <div style='background:{COLORS['gold']}33; border-radius:10px; padding:14px 18px; box-shadow:0 1px 4px #28361822; color:{COLORS['dark_green']};'>
            <b>📘 About this flat:</b> {user_notes[flat_type]}<br>
            <span style='font-size:0.98em; color:{COLORS['olive']};'>This estimate is based on Singapore's latest HDB resale data and representative features.<br>
            For financial planning only—actual sale prices may vary.</span>
            </div>
            """, unsafe_allow_html=True
        )
    except Exception as e:
        st.error(f"Error making prediction: {e}")

# Subtle divider and gently branded footer
st.markdown(f"<hr style='border:1.5px solid {COLORS['olive']}33; margin-top:2.5em; margin-bottom:1.3em;'/>", unsafe_allow_html=True)
