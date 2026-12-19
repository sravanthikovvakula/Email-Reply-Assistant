
import streamlit as st
from modules.reply_generator import generate_reply

# ---------------------------------
# PAGE CONFIGURATION
# ---------------------------------
st.set_page_config(
    page_title="AI Email Reply Assistant",
    page_icon="💌",
    layout="centered"
)

# ---------------------------------
# SESSION STATE
# ---------------------------------
if "reply" not in st.session_state:
    st.session_state.reply = ""

if "email_input" not in st.session_state:
    st.session_state.email_input = ""

def clear_all():
    st.session_state.email_input = ""
    st.session_state.reply = ""

# ---------------------------------
# CUSTOM CSS
# ---------------------------------
st.markdown("""
<style>

.stApp {
    background: linear-gradient(
        -45deg,
        #f5edff,
        #fff0f5,
        #eaf4ff,
        #fff7ed
    );
    background-size: 400% 400%;
    animation: backgroundMove 15s ease infinite;
}

@keyframes backgroundMove {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}

.block-container {
    max-width: 850px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

.hero {
    background: rgba(255,255,255,0.75);
    backdrop-filter: blur(14px);
    border: 1px solid rgba(255,255,255,0.85);
    padding: 38px 25px;
    border-radius: 25px;
    text-align: center;
    margin-bottom: 30px;
    box-shadow: 0 12px 35px rgba(130,100,170,0.12);
}

.hero h1 {
    color: #72538f !important;
    font-size: 32px;
    font-weight: 750;
}

.hero p {
    color: #89749e !important;
    font-size: 16px;
}

.envelope {
    font-size: 50px;
    animation: float 3s ease-in-out infinite;
}

@keyframes float {
    0%, 100% { transform: translateY(0); }
    50% { transform: translateY(-10px); }
}

.section-title {
    color: #76568f;
    font-size: 21px;
    font-weight: 700;
    margin: 24px 0 12px;
}

.stTextArea textarea {
    background: rgba(255,255,255,0.92) !important;
    border: 1px solid #e7d8f2 !important;
    border-radius: 15px !important;
    color: #554761 !important;
}

.stTextArea textarea:focus {
    border-color: #b69bd6 !important;
    box-shadow: 0 0 0 3px rgba(182,155,214,0.15);
}

.stSelectbox div[data-baseweb="select"] > div {
    background: rgba(255,255,255,0.9);
    border-radius: 12px;
    border-color: #e7d8f2;
}

div.stButton > button,
div.stDownloadButton > button {
    border-radius: 13px;
    min-height: 48px;
    font-weight: 650;
    transition: all 0.3s ease;
    box-shadow: 0 4px 12px rgba(130,100,160,0.10);
    border: 1px solid #dfd1ef;
}

div.stButton > button:hover,
div.stDownloadButton > button:hover {
    transform: translateY(-3px);
    box-shadow: 0 8px 18px rgba(130,100,160,0.18);
    border-color: #aa8bc9;
}

div.stButton > button[kind="primary"] {
    background: linear-gradient(120deg,#b99be5,#e8a9ce);
    color: white;
    border: none;
}

.reply-card {
    background: rgba(255,255,255,0.85);
    padding: 22px;
    border-radius: 16px;
    border: 1px solid #e7d8f2;
    box-shadow: 0 5px 18px rgba(130,100,170,0.10);
}

.footer {
    text-align: center;
    color: #897a98;
    padding: 20px;
    font-size: 14px;
}

@media (prefers-reduced-motion: reduce) {
    .stApp, .envelope {
        animation: none !important;
    }
}

</style>
""", unsafe_allow_html=True)

# ---------------------------------
# HEADER
# ---------------------------------
st.markdown("""
<div class="hero">
    <div class="envelope">💌</div>
    <h1>AI Email Reply Assistant</h1>
    <p>Write smarter emails with the power of Gemini AI.</p>
    <p>✨ Fast &nbsp; • &nbsp; Simple &nbsp; • &nbsp; Professional ✨</p>
</div>
""", unsafe_allow_html=True)

# ---------------------------------
# EMAIL INPUT
# ---------------------------------
st.markdown(
    '<div class="section-title">✉️ Enter Your Received Email</div>',
    unsafe_allow_html=True
)

email = st.text_area(
    "Paste your received email",
    placeholder="Example: Hello, I would like to schedule a meeting...",
    height=180,
    key="email_input"
)

st.caption(f"📝 Characters entered: {len(email)}")

# ---------------------------------
# REPLY SETTINGS
# ---------------------------------
st.markdown(
    '<div class="section-title">⚙️ Customize Your Reply</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:
    tone = st.selectbox(
        "Choose Reply Tone",
        ["Professional", "Friendly", "Formal", "Polite"]
    )

with col2:
    length = st.selectbox(
        "Choose Reply Length",
        ["Short", "Medium", "Detailed"]
    )

# ---------------------------------
# GENERATE AND CLEAR BUTTONS
# ---------------------------------
col1, col2 = st.columns(2)

with col1:
    generate = st.button(
        "✨ Generate Reply",
        use_container_width=True,
        type="primary"
    )

with col2:
    st.button(
        "🗑️ Clear All",
        use_container_width=True,
        on_click=clear_all
    )

# ---------------------------------
# GENERATE REPLY
# ---------------------------------
if generate:

    if email.strip():

        try:
            with st.spinner("💌 Gemini AI is preparing your reply..."):

                result = generate_reply(email, tone, length)

            if result and not result.startswith("Error generating reply:"):

                st.session_state.reply = result

                st.success(
                    "Your email reply was generated successfully!"
                )

            else:
                st.session_state.reply = ""
                st.error(result or "Unable to generate reply.")

        except Exception as e:
            st.error(f"Something went wrong: {e}")

    else:
        st.warning("Please enter an email first.")

# ---------------------------------
# DISPLAY GENERATED REPLY
# ---------------------------------
if st.session_state.reply:

    st.divider()

    st.markdown("""
    <div class="section-title">
        ✨ Your AI Generated Reply
    </div>
    <p style="color:#89749e;">
        Your personalized email response is ready!
    </p>
    """, unsafe_allow_html=True)

    st.markdown('<div class="reply-card">', unsafe_allow_html=True)

    st.code(
        st.session_state.reply,
        language=None
    )

    st.markdown('</div>', unsafe_allow_html=True)

    # ---------------------------------
    # DOWNLOAD BUTTON
    # ---------------------------------
    st.download_button(
        label="⬇️ Download Reply",
        data=st.session_state.reply,
        file_name="email_reply.txt",
        mime="text/plain",
        use_container_width=True
    )

    # ---------------------------------
    # REGENERATE BUTTON
    # ---------------------------------
    if st.button(
        "🔄 Regenerate Reply",
        use_container_width=True
    ):

        try:
            with st.spinner("Generating another reply..."):

                result = generate_reply(email, tone, length)

            if result and not result.startswith("Error generating reply:"):

                st.session_state.reply = result
                st.rerun()

            else:
                st.error(result or "Unable to regenerate reply.")

        except Exception as e:
            st.error(f"Something went wrong: {e}")

# ---------------------------------
# FOOTER
# ---------------------------------
st.divider()

st.markdown("""
<div class="footer">
    <div style="font-size:28px;">💌</div>
    <b>AI Email Reply Assistant</b>
    <p>Powered by Google Gemini AI</p>
    <p>Built with Python and Streamlit</p>
    <p>Made with ✨</p>
</div>
""", unsafe_allow_html=True)
