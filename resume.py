import streamlit as st
import PyPDF2
import nltk
import os

# =========================
# ✅ Setup NLTK safely
# =========================

nltk_data_path = os.path.join(os.getcwd(), "nltk_data")
os.makedirs(nltk_data_path, exist_ok=True)
nltk.data.path.append(nltk_data_path)

# Download only if not already present
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt', download_dir=nltk_data_path)

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords', download_dir=nltk_data_path)

from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

# Cache stopwords (performance boost)
STOP_WORDS = set(stopwords.words('english'))

# =========================
# 📄 Extract text from PDF
# =========================
def extract_text_from_pdf(file):
    pdf_reader = PyPDF2.PdfReader(file)
    text = ""
    for page in pdf_reader.pages:
        extracted = page.extract_text()
        if extracted:
            text += extracted
    return text


# =========================
# 🧠 Process text
# =========================
def process_text(text):
    words = word_tokenize(text.lower())
    filtered_words = [
        w for w in words
        if w.isalnum() and w not in STOP_WORDS
    ]
    return set(filtered_words)


# =========================
# 📊 Calculate match %
# =========================
def calculate_match(resume_text, job_desc):
    resume_words = process_text(resume_text)
    job_words = process_text(job_desc)

    if len(job_words) == 0:
        return 0

    matched_words = resume_words.intersection(job_words)
    match_percent = (len(matched_words) / len(job_words)) * 100

    return round(match_percent, 2)


# =========================
# 🎨 UI Styling
# =========================
st.markdown("""
<style>

/* Background */
.stApp {
    background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
    color: white;
}

/* Title */
h1 {
    color: #d4b5ff;
    text-align: center;
    font-weight: 700;
}

/* File uploader */
[data-testid="stFileUploader"] {
    background-color: #1e1e2f;
    border-radius: 12px;
    padding: 15px;
    border: 1px solid #7a5cff;
}

/* Text area */
textarea {
    background-color: #1e1e2f !important;
    color: white !important;
    border-radius: 10px !important;
    border: 1px solid #7a5cff !important;
}

/* Button */
.stButton > button {
    background: linear-gradient(90deg, #7a5cff, #b388ff);
    color: white;
    border-radius: 10px;
    border: none;
    padding: 10px 20px;
    font-weight: bold;
}

/* Hover */
.stButton > button:hover {
    transform: scale(1.05);
}

</style>
""", unsafe_allow_html=True)


# =========================
# 🖥️ Streamlit App UI
# =========================
st.title("📄 AI Resume Scanner")

uploaded_file = st.file_uploader("Upload Resume (PDF)", type="pdf")
job_desc = st.text_area("Paste Job Description")


# =========================
# ▶️ Main Logic
# =========================
if uploaded_file is not None and job_desc:

    with st.spinner("Analyzing resume... 🔍"):
        resume_text = extract_text_from_pdf(uploaded_file)
        score = calculate_match(resume_text, job_desc)

    st.subheader(f"Match Score: {score}%")

    # Result feedback
    if score > 70:
        st.success("Great match! 🎯")
    elif score > 40:
        st.warning("Moderate match 👍")
    else:
        st.error("Low match ❌")