# =========================================================
# SPAMORA AI - QUANTUM CYBER EDITION
# NEXT-GEN AI SPAM DETECTION PLATFORM
# =========================================================

# =========================================================
# IMPORT LIBRARIES
# =========================================================

import streamlit as st
import pickle
import time
import random

# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="Spamora AI",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# LOAD MODEL & VECTORIZER
# =========================================================

model = pickle.load(open("spam_model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

# =========================================================
# ADVANCED CYBERPUNK CSS
# =========================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Inter:wght@300;400;500;600;700;800&display=swap');

/* =========================================================
GLOBAL
========================================================= */

html, body, [class*="css"]{
    font-family: 'Inter', sans-serif;
    scroll-behavior:smooth;
}

/* =========================================================
MAIN BACKGROUND
========================================================= */

.stApp{
    background:
        radial-gradient(circle at top left, rgba(0,255,255,0.14), transparent 25%),
        radial-gradient(circle at bottom right, rgba(168,85,247,0.20), transparent 30%),
        radial-gradient(circle at center, rgba(255,0,128,0.14), transparent 40%),
        linear-gradient(135deg,#020617,#081120,#0f172a,#111827,#030712);

    color:white;
    overflow-x:hidden;
}

/* =========================================================
ANIMATED GRID
========================================================= */

.stApp::before{
    content:"";
    position:fixed;
    width:100%;
    height:100%;
    top:0;
    left:0;

    background-image:
        linear-gradient(rgba(255,255,255,0.03) 1px, transparent 1px),
        linear-gradient(90deg, rgba(255,255,255,0.03) 1px, transparent 1px);

    background-size:40px 40px;

    animation:gridMove 18s linear infinite;

    z-index:-3;
}

@keyframes gridMove{
    from{
        transform:translateY(0px);
    }
    to{
        transform:translateY(40px);
    }
}

/* =========================================================
HIDE STREAMLIT DEFAULTS
========================================================= */

#MainMenu {visibility:hidden;}
footer {visibility:hidden;}
header {visibility:hidden;}

/* =========================================================
FLOATING GLOW BLOBS
========================================================= */

.blob{
    position:fixed;
    border-radius:50%;
    filter:blur(90px);
    opacity:0.35;
    z-index:-2;
    animation:blobFloat 12s infinite alternate ease-in-out;
}

.blob1{
    width:350px;
    height:350px;
    background:#00F5FF;
    top:5%;
    left:5%;
}

.blob2{
    width:450px;
    height:450px;
    background:#9333EA;
    bottom:0%;
    right:5%;
}

.blob3{
    width:300px;
    height:300px;
    background:#FF0080;
    top:45%;
    left:40%;
}

@keyframes blobFloat{
    from{
        transform:translateY(0px) scale(1);
    }

    to{
        transform:translateY(-40px) scale(1.1);
    }
}

/* =========================================================
FLOATING PARTICLES
========================================================= */

.particle{
    position:fixed;
    width:6px;
    height:6px;
    background:rgba(0,255,255,0.6);
    border-radius:50%;
    top:100%;
    z-index:-1;
    box-shadow:0 0 15px rgba(0,255,255,0.9);

    animation:floatUp linear infinite;
}

@keyframes floatUp{

    0%{
        transform:translateY(0px) scale(0.5);
        opacity:0;
    }

    10%{
        opacity:1;
    }

    100%{
        transform:translateY(-120vh) scale(1.4);
        opacity:0;
    }
}

/* =========================================================
HERO TITLE
========================================================= */

.hero-title{
    font-family:'Orbitron',sans-serif;
    font-size:95px;
    font-weight:900;
    text-align:center;
    margin-top:15px;

    background:linear-gradient(
        90deg,
        #00F5FF,
        #9333EA,
        #FF0080,
        #00F5FF
    );

    background-size:300%;

    -webkit-background-clip:text;
    -webkit-text-fill-color:transparent;

    animation:gradientMove 8s infinite linear;
}

@keyframes gradientMove{

    0%{
        background-position:0%;
    }

    100%{
        background-position:300%;
    }
}

.hero-subtitle{
    text-align:center;
    color:#CBD5E1;
    font-size:24px;
    margin-top:-10px;
    margin-bottom:40px;

    animation:fadeUp 1.5s ease;
}

/* =========================================================
FADE ANIMATION
========================================================= */

@keyframes fadeUp{

    from{
        opacity:0;
        transform:translateY(30px);
    }

    to{
        opacity:1;
        transform:translateY(0px);
    }
}

/* =========================================================
METRIC CARDS
========================================================= */

/* =========================================================
METRIC CARDS - SMALLER PROFESSIONAL VERSION
========================================================= */

.metric-card{
    position:relative;

    background:rgba(255,255,255,0.045);

    border-radius:22px;

    padding:18px 12px;

    text-align:center;

    overflow:hidden;

    transition:0.35s ease;

    border:1px solid rgba(255,255,255,0.07);

    backdrop-filter:blur(16px);

    animation:fadeUp 1s ease;

    min-height:130px;
}

.metric-card:hover{

    transform:translateY(-5px) scale(1.02);

    box-shadow:
        0 10px 28px rgba(168,85,247,0.25),
        0 0 18px rgba(0,255,255,0.15);
}

.metric-card::before{

    content:"";

    position:absolute;

    width:180%;

    height:45px;

    background:rgba(255,255,255,0.06);

    transform:rotate(45deg);

    top:-70px;
    left:-120%;

    transition:1s;
}

.metric-card:hover::before{
    left:120%;
}

/* =========================================================
METRIC TITLE
========================================================= */

.metric-card h3{

    font-size:16px;

    font-weight:600;

    color:#CBD5E1;

    margin-bottom:12px;

    letter-spacing:0.5px;
}

/* =========================================================
METRIC VALUE
========================================================= */

.metric-card h1{

    font-size:26px;

    font-weight:800;

    margin:0;

    background:linear-gradient(
        90deg,
        #00F5FF,
        #A855F7,
        #FF0080
    );

    -webkit-background-clip:text;

    -webkit-text-fill-color:transparent;
}

/* =========================================================
GLASS CARD
========================================================= */

.glass-card{
    position:relative;

    background:rgba(255,255,255,0.05);

    border:1px solid rgba(255,255,255,0.08);

    backdrop-filter:blur(22px);

    border-radius:35px;

    padding:40px;

    overflow:hidden;

    box-shadow:
        0 8px 32px rgba(0,0,0,0.4),
        inset 0 0 20px rgba(255,255,255,0.03);

    animation:fadeUp 1s ease;
}

.glass-card::before{
    content:"";

    position:absolute;

    inset:0;

    padding:1px;

    border-radius:35px;

    background:linear-gradient(
        135deg,
        rgba(0,255,255,0.6),
        rgba(168,85,247,0.5),
        rgba(255,0,128,0.5)
    );

    -webkit-mask:
        linear-gradient(#fff 0 0) content-box,
        linear-gradient(#fff 0 0);

    -webkit-mask-composite:xor;

    mask-composite:exclude;
}

/* =========================================================
TEXTAREA
========================================================= */

textarea{
    background:rgba(2,6,23,0.95)!important;

    color:white!important;

    border-radius:25px!important;

    border:1px solid rgba(0,255,255,0.35)!important;

    padding:20px!important;

    font-size:18px!important;

    transition:0.3s ease!important;
}

textarea:focus{
    border:1px solid #00F5FF!important;

    box-shadow:
        0 0 15px rgba(0,255,255,0.35),
        0 0 35px rgba(147,51,234,0.25)!important;
}

/* =========================================================
BUTTON
========================================================= */

.stButton>button{

    width:100%;

    height:4em;

    border:none;

    border-radius:25px;

    font-size:20px;

    font-weight:700;

    color:white;

    background:linear-gradient(
        90deg,
        #00F5FF,
        #9333EA,
        #FF0080
    );

    background-size:300%;

    animation:gradientMove 6s linear infinite;

    transition:0.4s ease;

    box-shadow:
        0 10px 30px rgba(147,51,234,0.4);
}

.stButton>button:hover{

    transform:scale(1.03);

    box-shadow:
        0 15px 40px rgba(0,255,255,0.4),
        0 0 25px rgba(255,0,128,0.3);
}

/* =========================================================
RESULT BOXES
========================================================= */

.result-spam,
.result-safe{

    position:relative;

    overflow:hidden;

    padding:35px;

    border-radius:30px;

    text-align:center;

    font-size:34px;

    font-weight:800;

    margin-top:30px;

    animation:fadeUp 1s ease;
}

.result-spam{

    background:linear-gradient(90deg,#ff0844,#ff5e62);

    box-shadow:0 15px 40px rgba(255,0,0,0.4);
}

.result-safe{

    background:linear-gradient(90deg,#00c853,#64dd17);

    box-shadow:0 15px 40px rgba(0,255,127,0.3);
}

/* =========================================================
SIDEBAR
========================================================= */

[data-testid="stSidebar"]{

    background:rgba(2,6,23,0.92);

    border-right:1px solid rgba(255,255,255,0.06);

    backdrop-filter:blur(20px);
}

/* =========================================================
FOOTER
========================================================= */

.footer{
    text-align:center;

    margin-top:60px;

    color:#94A3B8;

    font-size:14px;

    letter-spacing:2px;
}

/* =========================================================
SCROLLBAR
========================================================= */

::-webkit-scrollbar{
    width:8px;
}

::-webkit-scrollbar-thumb{
    background:linear-gradient(#00F5FF,#9333EA,#FF0080);
    border-radius:10px;
}
            
            /* =========================================================
MOBILE RESPONSIVE DESIGN
========================================================= */

@media screen and (max-width: 1024px){

    .hero-title{
        font-size:70px;
    }

    .hero-subtitle{
        font-size:20px;
    }

    .glass-card{
        padding:30px;
    }

    textarea{
        font-size:16px!important;
    }
}

/* =========================================================
TABLET RESPONSIVE
========================================================= */

@media screen and (max-width: 768px){

    .hero-title{

        font-size:52px;

        line-height:1.1;

        margin-top:10px;
    }

    .hero-subtitle{

        font-size:16px;

        margin-top:5px;

        margin-bottom:25px;

        padding:0px 10px;
    }

    .glass-card{

        padding:22px;

        border-radius:28px;
    }

    .metric-card{

        min-height:105px;

        padding:14px 10px;

        border-radius:18px;
    }

    .metric-card h3{

        font-size:13px;

        margin-bottom:8px;
    }

    .metric-card h1{

        font-size:18px;
    }

    textarea{

        font-size:15px!important;

        min-height:180px!important;

        border-radius:18px!important;
    }

    .stButton>button{

        height:3.4em;

        font-size:17px;

        border-radius:18px;
    }

    .result-spam,
    .result-safe{

        font-size:24px;

        padding:24px;

        border-radius:22px;
    }

    .footer{

        font-size:11px;

        padding-bottom:15px;
    }

    .blob1{
        width:220px;
        height:220px;
    }

    .blob2{
        width:280px;
        height:280px;
    }

    .blob3{
        width:180px;
        height:180px;
    }
}

/* =========================================================
MOBILE RESPONSIVE
========================================================= */

@media screen and (max-width: 480px){

    .hero-title{

        font-size:40px;

        line-height:1.15;

        margin-top:5px;
    }

    .hero-subtitle{

        font-size:13px;

        letter-spacing:1px;

        margin-bottom:20px;
    }

    .glass-card{

        padding:18px;

        border-radius:22px;
    }

    .metric-card{

        min-height:90px;

        padding:10px 8px;

        border-radius:15px;
    }

    .metric-card h3{

        font-size:11px;

        margin-bottom:6px;
    }

    .metric-card h1{

        font-size:15px;

        line-height:1.2;
    }

    textarea{

        font-size:14px!important;

        min-height:150px!important;

        padding:15px!important;

        border-radius:15px!important;
    }

    .stButton>button{

        height:3em;

        font-size:15px;

        border-radius:15px;
    }

    .result-spam,
    .result-safe{

        font-size:18px;

        padding:18px;

        border-radius:18px;
    }

    .footer{

        font-size:10px;

        letter-spacing:1px;
    }

    .blob1{
        width:150px;
        height:150px;
    }

    .blob2{
        width:200px;
        height:200px;
    }

    .blob3{
        width:120px;
        height:120px;
    }

    .particle{
        width:4px;
        height:4px;
    }

    [data-testid="stSidebar"]{
        background:rgba(2,6,23,0.98);
    }
}

/* =========================================================
STREAMLIT MOBILE FIXES
========================================================= */

.block-container{

    padding-top:1rem;

    padding-bottom:1rem;

    padding-left:1rem;

    padding-right:1rem;

    max-width:100%;
}

@media screen and (max-width: 768px){

    .block-container{

        padding-left:0.7rem;

        padding-right:0.7rem;
    }
}

/* =========================================================
PREVENT OVERFLOW
========================================================= */

html, body{
    overflow-x:hidden!important;
}

section.main > div{
    max-width:100%!important;
}

</style>
""", unsafe_allow_html=True)

# =========================================================
# GLOW BLOBS
# =========================================================

st.markdown("<div class='blob blob1'></div>", unsafe_allow_html=True)
st.markdown("<div class='blob blob2'></div>", unsafe_allow_html=True)
st.markdown("<div class='blob blob3'></div>", unsafe_allow_html=True)

# =========================================================
# FLOATING PARTICLES
# =========================================================

particles = ""

for i in range(35):

    particles += f"""
    <div class="particle"
    style="
        left:{random.randint(0,100)}%;
        animation-delay:{random.uniform(0,5)}s;
        animation-duration:{random.uniform(8,18)}s;
    "></div>
    """

st.markdown(particles, unsafe_allow_html=True)

# =========================================================
# HERO SECTION
# =========================================================

st.markdown(
    "<div class='hero-title'>⚡ SPAMORA AI</div>",
    unsafe_allow_html=True
)

st.markdown(
    "<div class='hero-subtitle'>QUANTUM CYBER SECURITY • AI THREAT ANALYSIS</div>",
    unsafe_allow_html=True
)

# =========================================================
# METRICS
# =========================================================

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class='metric-card'>
        <h3>📊 Detection Accuracy</h3>
        <h1>95.52%</h1>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class='metric-card'>
        <h3>🤖 AI Engine</h3>
        <h1>Logistic Regression</h1>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class='metric-card'>
        <h3>🧠 NLP Processor</h3>
        <h1>TF-IDF Hybrid</h1>
    </div>
    """, unsafe_allow_html=True)

st.write("")

# =========================================================
# MAIN CARD
# =========================================================

st.markdown("<div class='glass-card'>", unsafe_allow_html=True)

message = st.text_area(
    "📩 Enter Message for AI Analysis",
    height=240,
    placeholder="Paste suspicious SMS, or message here..."
)

predict = st.button("⚡ Analyze with Spamora AI")

st.markdown("</div>", unsafe_allow_html=True)

# =========================================================
# PREDICTION
# =========================================================

if predict:

    if message.strip() == "":

        st.warning("⚠ Please enter a message first")

    else:

        with st.spinner("🧠 Spamora AI is scanning for cyber threats..."):
            time.sleep(2)

        spam_keywords = [
            "aadhaar",
            "otp",
            "bank details",
            "kyc",
            "lucky draw",
            "claim reward",
            "verify account",
            "click link",
            "urgent",
            "lottery",
            "free money",
            "win cash",
            "account suspended",
            "gift card",
            "loan approval",
            "verify otp",
            "claim now"
        ]

        message_lower = message.lower()

        is_keyword_spam = False

        for word in spam_keywords:

            if word in message_lower:
                is_keyword_spam = True
                break

        # =================================================
        # HYBRID DETECTION
        # =================================================

        if is_keyword_spam:

            prediction = [1]

        else:

            transformed_message = vectorizer.transform([message])

            prediction = model.predict(transformed_message)

        # =================================================
        # SPAM RESULT
        # =================================================

        if prediction[0] == 1:

            st.markdown("""
            <div class='result-spam'>
                🚨 HIGH RISK SPAM DETECTED
            </div>
            """, unsafe_allow_html=True)

            st.error(
                "Threat detected. This message may contain phishing links, fraud attempts, or malicious content."
            )

            st.progress(96)

        # =================================================
        # SAFE RESULT
        # =================================================

        else:

            st.markdown("""
            <div class='result-safe'>
                ✅ MESSAGE VERIFIED SAFE
            </div>
            """, unsafe_allow_html=True)

            st.success(
                "No spam indicators detected. Message appears legitimate."
            )

            st.progress(12)

# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.title("⚡ SPAMORA AI")

    st.markdown("---")

    st.markdown("""

## 🛡️ AI Security Core

### 🤖 Detection Engine

- Logistic Regression AI
- Hybrid Threat Intelligence
- Real-Time Detection

### 🧠 NLP Intelligence

- TF-IDF Vectorization
- Smart Keyword Detection
- Modern Scam Filtering

### 🚀 Premium Features

- Quantum UI Design
- Glassmorphism Effects
- Dynamic Animations
- Cyberpunk Theme
- Floating Particles
- Aurora Glow Effects

### 🛠 Tech Stack

- Python
- Streamlit
- Scikit-learn
- Machine Learning

""")

    st.markdown("---")

    st.info("🔐 Enterprise-Level Cyber Threat Intelligence")

# =========================================================
# FOOTER
# =========================================================

st.markdown(
    """
    <div class='footer'>
        SPAMORA AI • QUANTUM CYBER SECURITY PLATFORM
    </div>
    """,
    unsafe_allow_html=True
)