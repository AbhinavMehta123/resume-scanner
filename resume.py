import streamlit as st
import PyPDF2
import nltk
import os

# =========================
# ✅ NLTK SETUP (DEPLOYMENT SAFE)
# =========================
nltk_data_path = os.path.join(os.getcwd(), "nltk_data")
os.makedirs(nltk_data_path, exist_ok=True)
nltk.data.path.append(nltk_data_path)

def setup_nltk():
    resources = [
        ("tokenizers/punkt", "punkt"),
        ("tokenizers/punkt_tab", "punkt_tab"),  # ⭐ FIX
        ("corpora/stopwords", "stopwords")
    ]

    for path, name in resources:
        try:
            nltk.data.find(path)
        except LookupError:
            nltk.download(name, download_dir=nltk_data_path)

setup_nltk()

from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

STOP_WORDS = set(stopwords.words('english'))

# =========================
# 📄 Extract text from PDF
# =========================
def extract_text_from_pdf(file):
    reader = PyPDF2.PdfReader(file)
    text = ""

    for page in reader.pages:
        extracted = page.extract_text()
        if extracted:
            text += extracted

    return text

# =========================
# 🧠 Process text
# =========================
def process_text(text):
    words = word_tokenize(text.lower())

    filtered = [
        word for word in words
        if word.isalnum() and word not in STOP_WORDS
    ]

    return set(filtered)

# =========================
# 📊 Match calculation
# =========================
def calculate_match(resume_text, job_desc):
    resume_words = process_text(resume_text)
    job_words = process_text(job_desc)

    if len(job_words) == 0:
        return 0

    matched = resume_words.intersection(job_words)

    score = (len(matched) / len(job_words)) * 100
    return round(score, 2)

# =========================
# 🎨 UI Styling
# =========================
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
    color: white;
}

h1 {
    text-align: center;
    color: #d4b5ff;
}

/* Button Styling */
div.stButton > button {
    width: 100%;
    height: 65px;
    font-size: 22px;
    font-weight: bold;
    border-radius: 14px;
    background: linear-gradient(90deg, #7a5cff, #b388ff);
    color: white;
    border: none;
    margin-top: 10px;
}

div.stButton > button:hover {
    transform: scale(1.03);
}
</style>
""", unsafe_allow_html=True)

# =========================
# 🖥️ UI
# =========================
st.title("🚀 AI Resume Scanner")

st.subheader("📤 Upload Resume")
uploaded_file = st.file_uploader("Choose your resume (PDF)", type="pdf")

st.subheader("📝 Job Description")
job_desc = st.text_area("Paste job description here")

submit = st.button("🔥 SUBMIT RESUME")

# =========================
# ▶️ MAIN LOGIC
# =========================
if submit:
    if uploaded_file and job_desc:

        with st.spinner("Analyzing resume... 🔍"):
            resume_text = extract_text_from_pdf(uploaded_file)
            score = calculate_match(resume_text, job_desc)

        st.subheader(f"📊 Match Score: {score}%")

        if score > 70:
            st.success("🔥 Excellent match! You're ready to apply.")
        elif score > 40:
            st.warning("⚡ Moderate match. Improve keywords.")
        else:
            st.error("❌ Low match. Update your resume.")

    else:
        st.warning("⚠️ Please upload resume and enter job description")