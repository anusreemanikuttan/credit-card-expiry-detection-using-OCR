# 💳 Credit Card Expiry Detection Using OCR

### Can a program read an expiry date from an image and tell whether a card is still valid?

This project uses **Optical Character Recognition (OCR)** to extract expiry dates from uploaded card images and determine whether they are expired or still valid.

Built with Python, OpenCV, Pytesseract, and Streamlit, the application provides a simple interface where users can upload an image and check its expiry status.

## ✨ Features

- Upload card images in JPG, JPEG, and PNG formats.
- Extract text from images using Tesseract OCR.
- Identify expiry dates using Regular Expressions.
- Convert two-digit years into four-digit years.
- Check expiry status using Python's `datetime` module.
- Display the extracted text, expiry date, and validity status.

## 🛠️ Technologies Used

- **Python** – Core programming language.
- **OpenCV** – Image processing.
- **Pytesseract** – Python interface for Tesseract OCR.
- **Tesseract OCR** – Text recognition engine.
- **Regular Expressions (re)** – Expiry date pattern matching.
- **Datetime** – Date and expiry validation.
- **Streamlit** – Interactive web application.


## 🔍 How It Works

1. **Image Upload:** The user uploads a sample card image.
2. **Image Processing:** OpenCV converts the image into grayscale.
3. **Text Extraction:** Tesseract OCR extracts text from the image.
4. **Date Detection:** Regular Expressions identify the expiry date.
5. **Date Conversion:** The extracted month and year are converted into a date format.
6. **Expiry Validation:** Python's `datetime` module determines whether the card has expired.
7. **Result Display:** Streamlit displays the extracted information and expiry status.

## 📌 Future Improvements

- Improve expiry date detection using image preprocessing.
- Identify expiry dates based on labels such as VALID THRU and EXP DATE.
- Improve OCR accuracy for different image qualities and orientations.

## ⚠️ Disclaimer

This project is developed for learning and demonstration purposes only.

Use fictional or test card images. Do not upload real payment card images or expose sensitive information such as card numbers, CVVs, or cardholder details.

This application only checks the expiry date extracted from an image. It does not verify card authenticity, activation, or transaction eligibility.