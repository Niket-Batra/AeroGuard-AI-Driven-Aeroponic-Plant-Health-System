# app.py

import streamlit as st
from PIL import Image

from ai_engine import AeroponicsClassifier 
from data_model import KnowledgeBase 

# --- 1. PAGE SETUP (DESIGN) ---
st.set_page_config(
    page_title="AeroGuard - Plant Doctor",
    page_icon="🌱",
    layout="wide"
)

st.markdown("""
    <style>
    /* Force text to be dark so it is visible */
    .stApp {
        background-color: #f0f8ff; /* Alice Blue Background */
        color: black;
    }
    h1, h2, h3 { color: #004d40 !important; } /* Dark Green Headings */
    
    /* Friendly Card Design for Results */
    .result-box {
        background-color: white;
        padding: 20px;
        border-radius: 15px;
        border-left: 10px solid #009688;
        box-shadow: 2px 2px 10px rgba(0,0,0,0.1);
        color: black;
    }
    </style>
""", unsafe_allow_html=True)

# --- 2. MAIN APP FUNCTION ---

def main():
    ai_bot = AeroponicsClassifier('aeroponics_model.h5') 

    # --- SIDEBAR (Left Panel) ---
    with st.sidebar:
        st.image("https://cdn-icons-png.flaticon.com/512/628/628283.png", width=100)
        st.title("🌱 AeroGuard")
        st.write("Welcome to your personal Aeroponic Plant Doctor.")
        st.info("Supported Plants: Tomato, Potato, Pepper, Strawberry, Grape, Cherry")
        
        # Checking if AI is ready
        if ai_bot.model:
            st.success("✅ AI Brain is Ready!")
        else:
            st.error("❌ AI Brain Failed to Load.")

    # --- MAIN SCREEN ---
    st.title("🏥 Aeroponic Plant Health Check")
    st.write("Upload a photo of a plant leaf, and our AI will tell you if it's healthy or sick.")

    tab1, tab2 = st.tabs(["📸 Check Health (Scan)", "📚 Library (Learn)"])

    with tab1:
        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Step 1: Upload Photo")
            uploaded_file = st.file_uploader("Choose a leaf image...", type=["jpg", "png", "jpeg"])
            
            if uploaded_file:
                # Display the image user uploaded
                image = Image.open(uploaded_file)
                st.image(image, caption="Your Image", use_column_width=True)

        with col2:
            st.subheader("Step 2: AI Diagnosis")
            
            # Show button only if image is uploaded
            if uploaded_file:
                if st.button("🔍 Check Disease Now", type="primary"):
                    
                    if ai_bot.model is None:
                        st.error("System Error: AI Model is missing.")
                    else:
                        with st.spinner("AI is examining the leaf..."):
                            
                            disease_name, confidence = ai_bot.predict(image)
                            
                            clean_name, info = KnowledgeBase.get_info(disease_name)
                            
                            # Display Result in a nice box
                            st.markdown(f"""
                            <div class="result-box" style="border-left-color: {info['color']};">
                                <h2 style="color: {info['color']};">Result: {clean_name}</h2>
                                <p><b>Confidence:</b> {confidence:.2f}%</p>
                                <hr>
                                <p><b>🩺 Symptoms:</b> {info['symptoms']}</p>
                                <p><b>🧪 Aeroponic Cure:</b> {info['cure_action']}</p>
                            </div>
                            """, unsafe_allow_html=True)
            else:
                st.info("👈 Please upload an image on the left to start.")

    # TAB 2: LIBRARY (Dictionary)
    with tab2:
        st.header("📚 Disease Encyclopedia")
        st.write("Click on a disease name to learn how to fix it.")
        
        all_diseases = ai_bot.class_names
        
        for disease in all_diseases:
            name, details = KnowledgeBase.get_info(disease)
            with st.expander(f"🌿 {name}"):
                st.write(f"**Symptoms:** {details['symptoms']}")
                st.write(f"**Cure:** {details['cure_action']}")
                st.write(f"**Organic Solution:** {details['organic_action']}")

# --- ENTRY POINT ---
if __name__ == "__main__":
    main()