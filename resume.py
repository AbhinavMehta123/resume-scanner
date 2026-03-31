import streamlit as st
import PyPDF2

# =========================
# 🧠 Simple Stopwords List
# (No NLTK dependency)
# =========================
STOP_WORDS = {
    "a","an","the","and","or","but","if","while","with","to","from","of",
    "at","by","for","in","on","out","up","down","is","am","are","was","were",
    "be","been","being","have","has","had","do","does","did","will","would",
    "shall","should","may","might","must","can","could","as","about","into",
    "over","after","before","between","through","during","above","below"
}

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
# 🧠 Process text (No NLTK)
# =========================
def process_text(text):
    words = text.lower().split()

    filtered_words = [
        w.strip(".,!?:;()[]{}")  # remove punctuation
        for w in words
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
# 🖥️ Streamlit UI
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

    if score > 70:
        st.success("Great match! 🎯")
    elif score > 40:
        st.warning("Moderate match 👍")
    else:
        st.error("Low match ❌")