import streamlit as st
import cv2
import pytesseract
import re
import numpy as np
from datetime import datetime
from PIL import Image

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

st.set_page_config(
    page_title="Card Expiry Detection",
    page_icon="💳"
)

st.title("Credit Card Expiry Detection 💳")

st.write("Upload a card image to check its expiry status.")

uploaded_file = st.file_uploader("Upload Card Image",type=["jpg", "jpeg", "png"])

if uploaded_file is not None:

    image = Image.open(uploaded_file).convert("RGB")

    st.image(image, caption="Uploaded Image", use_container_width=True)

    img = np.array(image)

    img = cv2.cvtColor(img, cv2.COLOR_RGB2BGR)

    if img is None:
        st.error("Image not found")

    else:

        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

        text = pytesseract.image_to_string(gray)

        pattern = r'\b(0[1-9]|1[0-2])[/\-](\d{2}|\d{4})\b'
        matches = re.findall(pattern, text)

        if matches:
            month, year = matches[0]
            if len(year) == 2:
                year = '20' + year

            st.subheader("Expiry Date")
            st.write(f"{month}/{year}")

            expiry_date = datetime(int(year), int(month), 1)
            current_date = datetime.now()
            next_month = (int(month) % 12) + 1
            next_year = int(year) + (int(month) // 12) 
            expiry_limit = datetime(next_year, next_month, 1)
            if current_date >= expiry_limit:
                st.error("❌ Card Expired")

            else:
                st.success("✅ Card is Valid")

        else:
            st.warning("Expiry date not found. Please upload a clearer image.")