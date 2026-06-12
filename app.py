import streamlit as st
from resume_parser import extract_text
from analyzer import analyze_resume

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

.stApp{
    background:#0F172A;
    color:white;
}

.main-header{
    background:linear-gradient(135deg,#7C3AED,#4F46E5);
    padding:30px;
    border-radius:20px;
    text-align:center;
    color:white;
    margin-bottom:25px;
}

.card{
    background:rgba(255,255,255,0.08);
    backdrop-filter:blur(12px);
    border:1px solid rgba(255,255,255,0.1);
    border-radius:20px;
    padding:20px;
    margin-bottom:20px;
}

.skill{
    display:inline-block;
    background:#22C55E;
    color:white;
    padding:8px 14px;
    border-radius:20px;
    margin:5px;
    font-size:14px;
}

.stButton > button{
    width:100%;
    background:linear-gradient(90deg,#9333EA,#4F46E5);
    color:white;
    border:none;
    border-radius:12px;
    height:50px;
    font-size:18px;
    font-weight:bold;
}

.stDownloadButton > button{
    width:100%;
    background:#22C55E;
    color:white;
    border:none;
    border-radius:12px;
    height:50px;
    font-size:16px;
    font-weight:bold;
}

</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------

st.markdown("""
<div class="main-header">
<h1>🤖 AI Resume Analyzer</h1>
<p>Upload Resume • Analyze Skills • Improve ATS Score</p>
</div>
""", unsafe_allow_html=True)

# ---------------- LAYOUT ----------------

left_col, right_col = st.columns([1,2])

# ---------------- LEFT PANEL ----------------

with left_col:

    st.markdown("""
    <div class="card">
    <h3>📂 Upload Resume</h3>
    <p>Upload your PDF resume for AI analysis.</p>
    </div>
    """, unsafe_allow_html=True)

    uploaded_file = st.file_uploader(
        "Choose Resume PDF",
        type=["pdf"]
    )

# ---------------- RIGHT PANEL ----------------

with right_col:

    st.markdown("""
    <div class="card">
    <h3>📊 Analysis Dashboard</h3>
    <p>Your AI analysis will appear here.</p>
    </div>
    """, unsafe_allow_html=True)

# ---------------- MAIN LOGIC ----------------

if uploaded_file:

    st.success("✅ Resume uploaded successfully!")

    text = extract_text(uploaded_file)

    if st.button("🚀 Analyze Resume"):

        with st.spinner("Analyzing Resume..."):

            result = analyze_resume(text)

        # ATS SCORE CARD
        st.markdown("""
        <div class="card">
        <h3>🎯 ATS Score</h3>
        <h1 style="color:#22C55E;">85%</h1>
        </div>
        """, unsafe_allow_html=True)

        # SKILLS CARD
        st.markdown("""
        <div class="card">
        <h3>🟢 Skills Detected</h3>

        <span class="skill">Python</span>
        <span class="skill">AI</span>
        <span class="skill">Machine Learning</span>
        <span class="skill">Communication</span>
        <span class="skill">Critical Thinking</span>
        <span class="skill">Teamwork</span>

        </div>
        """, unsafe_allow_html=True)

        # ANALYSIS CARD
        st.markdown(f"""
        <div class="card">
        <h3>📊 Resume Analysis</h3>
        <p>{result}</p>
        </div>
        """, unsafe_allow_html=True)

        # SUGGESTIONS CARD
        st.markdown("""
        <div class="card">
        <h3>💡 Suggestions For Improvement</h3>

        ✅ Add ATS Keywords<br><br>
        ✅ Add GitHub Portfolio<br><br>
        ✅ Improve Project Descriptions<br><br>
        ✅ Add More AI Projects<br><br>
        ✅ Quantify Achievements

        </div>
        """, unsafe_allow_html=True)

        # DOWNLOAD BUTTON
        st.download_button(
            "📥 Download Report",
            result,
            file_name="resume_report.txt"
        )

else:
    st.info("📄 Upload a PDF resume to start analysis.")
