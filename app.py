
import os
import json
import streamlit as st
import pymupdf
from dotenv import load_dotenv
from openai import OpenAI

# ==========================================================
# 1. CONFIGURATION - EXISTING BACKEND PRESERVED
# ==========================================================

st.set_page_config(
    page_title="AI Document Intelligence",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="collapsed"
)

load_dotenv()
API_KEY = os.getenv("OPENAI_API_KEY")

# ==========================================================
# 2. PROFESSIONAL FRONTEND DESIGN
# ==========================================================

st.markdown("""
<style>
/* Main page */
.stApp {
    background: #f4f7fc;
    color: #18243a;
}

.block-container {
    max-width: 1450px;
    padding-top: 1.3rem;
    padding-bottom: 1rem;
}

/* Hide default Streamlit chrome */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header[data-testid="stHeader"] {
    background: transparent;
}

/* Typography */
h1, h2, h3 {
    color: #152747 !important;
    letter-spacing: -0.5px;
}

p, label {
    color: #40516b;
}

/* Top navigation */
.topbar {
    background: linear-gradient(110deg, #101d3b 0%, #172e58 60%, #263f79 100%);
    padding: 20px 25px;
    border-radius: 18px;
    color: white;
    box-shadow: 0 8px 24px rgba(22, 42, 80, 0.16);
    margin-bottom: 15px;
}

.brand-title {
    color: #ffffff !important;
    font-size: 23px;
    font-weight: 800;
    margin: 0;
    letter-spacing: 1px;
}

.brand-subtitle {
    color: #c5d4f4 !important;
    font-size: 12px;
    margin-top: 4px;
}

.brand-logo {
    display: flex;
    width: 54px;
    height: 54px;
    align-items: center;
    justify-content: center;
    border-radius: 15px;
    background: linear-gradient(135deg, #39d6d0, #4e7cff);
    color: #ffffff;
    font-size: 21px;
    font-weight: 900;
    box-shadow: 0 5px 15px rgba(57, 214, 208, 0.25);
}

.system-status {
    color: #1B56A7;
    background: rgba(27, 190, 126, 0.16);
    border: 1px solid rgba(108, 255, 192, 0.28);
    border-radius: 30px;
    padding: 8px 13px;
    font-size: 12px;
    font-weight: 700;
    text-align: center;
}

/* Navigation links */
.navlinks {
    background: #ffffff;
    padding: 13px 20px;
    border: 1px solid #e3eaf5;
    border-radius: 13px;
    margin-bottom: 24px;
    box-shadow: 0 3px 12px rgba(25, 48, 90, 0.035);
}

.navlinks a {
    color: #425674 !important;
    text-decoration: none !important;
    font-size: 13px;
    font-weight: 700;
    margin-right: 25px;
}

.navlinks a:hover {
    color: #3975f6 !important;
}

/* Hero section */
.hero {
    position: relative;
    overflow: hidden;
    padding: 31px;
    border-radius: 22px;
    background: linear-gradient(115deg, #17274e 0%, #244b8e 58%, #416ee7 100%);
    color: white;
    margin-bottom: 23px;
    box-shadow: 0 12px 32px rgba(36, 75, 142, 0.17);
}

.hero:after {
    content: "";
    position: absolute;
    width: 250px;
    height: 250px;
    border-radius: 50%;
    right: -55px;
    top: -100px;
    background: rgba(83, 222, 225, 0.13);
}

.hero-eyebrow {
    color: #8ef0eb !important;
    text-transform: uppercase;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 2px;
}

.hero-title {
    color: #ffffff !important;
    font-size: 34px;
    font-weight: 800;
    line-height: 1.25;
    margin-top: 9px;
    margin-bottom: 10px;
}

.hero-description {
    color: #dbe7ff !important;
    font-size: 15px;
    line-height: 1.7;
    max-width: 760px;
}

.hero-tag {
    display: inline-block;
    background: rgba(255,255,255,0.12);
    border: 1px solid rgba(255,255,255,0.20);
    color: white !important;
    padding: 7px 12px;
    border-radius: 30px;
    font-size: 11px;
    margin: 5px 5px 0 0;
}

/* Feature cards */
.feature-card {
    background: #ffffff;
    border: 1px solid #e4eaf4;
    border-radius: 15px;
    padding: 19px;
    min-height: 125px;
    box-shadow: 0 4px 15px rgba(25, 48, 90, 0.035);
    margin-bottom: 10px;
}

.feature-icon {
    font-size: 23px;
    margin-bottom: 10px;
}

.feature-title {
    font-size: 14px;
    font-weight: 800;
    color: #203657 !important;
    margin-bottom: 6px;
}

.feature-description {
    color: #71809a !important;
    font-size: 12px;
    line-height: 1.6;
}

/* Section headings */
.section-label {
    color: #5374b5 !important;
    text-transform: uppercase;
    letter-spacing: 1.6px;
    font-size: 10px;
    font-weight: 800;
}

.section-description {
    color: #77859c !important;
    font-size: 13px;
    margin-top: -7px;
    margin-bottom: 16px;
}

/* Upload widget */
div[data-testid="stFileUploader"] {
    background: linear-gradient(135deg, #ffffff 0%, #edf4ff 48%, #e7fbfb 100%);
    border: 2px dashed #8ca9e8;
    border-radius: 18px;
    padding: 22px;
    box-shadow: 0 5px 20px rgba(57, 101, 183, 0.06);
}

div[data-testid="stFileUploader"] section {
    border: none;
    background: transparent;
}

/* Buttons */
.stButton > button,
.stDownloadButton > button {
    border-radius: 10px;
    font-weight: 700;
    min-height: 43px;
    transition: all 0.2s ease;
}

.stButton > button[kind="primary"] {
    background: linear-gradient(100deg, #2865df, #5486ff);
    border: none;
    color: white;
    box-shadow: 0 5px 14px rgba(45, 103, 226, 0.17);
}

.stButton > button[kind="primary"]:hover {
    background: linear-gradient(100deg, #1b4fbc, #3f70e7);
    box-shadow: 0 7px 18px rgba(45, 103, 226, 0.25);
}

.stDownloadButton > button {
    border: 1px solid #cbd8ee;
    background: white;
    color: #234779;
}

/* Metrics */
div[data-testid="stMetric"] {
    background: #ffffff;
    padding: 17px;
    border-radius: 13px;
    border: 1px solid #e3eaf5;
    box-shadow: 0 3px 12px rgba(25, 48, 90, 0.035);
}

div[data-testid="stMetricLabel"] {
    color: #64748b;
}

div[data-testid="stMetricValue"] {
    color: #204b91;
    font-weight: 800;
}

/* Expanders */
div[data-testid="stExpander"] {
    background: #ffffff;
    border: 1px solid #e0e8f4;
    border-radius: 12px;
    overflow: hidden;
}

/* Chat input */
div[data-testid="stChatInput"] {
    border-radius: 15px;
    border-color: #d2dff2;
    background: white;
}

/* Alerts */
div[data-testid="stAlert"] {
    border-radius: 12px;
}

/* Footer */
.custom-footer {
    background: linear-gradient(110deg, #101d3b, #203e70);
    border-radius: 17px;
    padding: 25px;
    color: white;
    margin-top: 35px;
    margin-bottom: 5px;
}

.footer-brand {
    color: #ffffff !important;
    font-size: 17px;
    font-weight: 800;
}

.footer-copy {
    color: #c4d2e9 !important;
    font-size: 11px;
    line-height: 1.8;
}

.footer-badge {
    display: inline-block;
    color: #b7fff0 !important;
    border: 1px solid #3f827d;
    background: rgba(52, 211, 190, 0.10);
    padding: 6px 10px;
    border-radius: 25px;
    font-size: 10px;
    font-weight: 700;
}

/* Responsive sizing */
@media (max-width: 700px) {
    .block-container {
        padding-left: 1rem;
        padding-right: 1rem;
    }

    .hero {
        padding: 22px;
    }

    .hero-title {
        font-size: 26px;
    }

    .navlinks a {
        display: inline-block;
        margin: 6px 12px 6px 0;
    }

    .topbar {
        padding: 16px;
    }
}
</style>
""", unsafe_allow_html=True)


# ==========================================================
# 3. EXISTING BACKEND HELPERS - UNCHANGED
# ==========================================================

defaults = {
    "document_text": "",
    "document_name": "",
    "document_pages": [],
    "analysis": None,
    "chat_history": [],
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


def get_openai_client():
    if not API_KEY:
        raise ValueError(
            "OpenAI API key not found. Check your .env file."
        )
    return OpenAI(api_key=API_KEY)

def ask_ai(system_prompt, user_prompt, max_tokens=4000, json_mode=False):
    client = get_openai_client()

    request_params = {
        "model": "gpt-4o-mini",
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        "temperature": 0.2,
        "max_tokens": max_tokens,
    }

    if json_mode:
        request_params["response_format"] = {
            "type": "json_object"
        }

    response = client.chat.completions.create(**request_params)

    return response.choices[0].message.content or ""

# ==========================================================
# 4. COMPANY BRANDING / TOP NAVIGATION
# ==========================================================

logo_path = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "company logo.webp"
)

col_logo, col_brand, col_status = st.columns(
    [0.65, 4.65, 1.5],
    vertical_alignment="center"
)

with col_logo:
    if os.path.exists(logo_path):
        st.image(logo_path, width=68)
    else:
        st.markdown(
            '<div class="brand-logo">AI</div>',
            unsafe_allow_html=True
        )

with col_brand:
    st.markdown(
        """
        <div style="margin-left:-22px; line-height:1.2;">
            <div style="
                color:#1B56A7;
                font-size:25px;
                font-weight:800;
                margin:0;
                padding:0;">
                AliceBlue
            </div>
            <div style="
                color:#71809a;
                font-size:12px;
                font-weight:700;
                margin-top:2px;
                padding:0;">
                AI-POWERED DOCUMENT INTELLIGENCE
            </div>
            <div style="
                color:#8C9091;
                font-size:12px;
                margin-top:3px;
                padding:0;">
                Your documents. Deeper insights. Smarter decisions.
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

with col_status:
    st.markdown(
        """
        <div class="system-status">
            ✦ AI WORKSPACE
        </div>
        """,
        unsafe_allow_html=True
    )

st.markdown(
    """
    <div class="navlinks">
        <a href="#home">⌂ Home</a>
        <a href="#analysis-workspace">▦ Document Workspace</a>
        <a href="#analysis-report">◈ AI Insights</a>
        <a href="#follow-up-assistant">✦ Ask AI</a>
        <a href="#platform-footer">ⓘ About Us</a>
    </div>
    """,
    unsafe_allow_html=True
)



# ==========================================================
# 5. HERO BANNER
# ==========================================================

st.markdown(
    """
    <div class="hero" id="home">
        <div class="hero-eyebrow">
            INTELLIGENCE · AUTOMATION · BUSINESS INSIGHTS
        </div>
        <div class="hero-title">
            Turn Documents Into<br>Decisions.
        </div>
        <div class="hero-description">
            Upload a business document and uncover its key findings,
            calculations, rules, inconsistencies and actionable insights.
            Ask questions in natural language and explore your document
            through an AI-powered workspace.
        </div>
        <div style="margin-top:16px;">
            <span class="hero-tag">✦ AI-Powered Analysis</span>
            <span class="hero-tag">▤ PDF Intelligence</span>
            <span class="hero-tag">⌕ Document Q&amp;A</span>
            <span class="hero-tag">◈ Business Insights</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True
)


# ==========================================================
# 6. FEATURE CARDS - FRONTEND ONLY
# ==========================================================

feature_columns = st.columns(4)

features = [
    (
        "🔍",
        "Smart Document Analysis",
        "Understand document purpose, key points and important details."
    ),
    (
        "🧮",
        "Calculation Intelligence",
        "Review formulas, numerical examples and calculation logic."
    ),
    (
        "🛡️",
        "Risk & Inconsistency Review",
        "Identify missing information, conflicting rules and possible errors."
    ),
    (
        "💬",
        "Conversational AI",
        "Ask follow-up questions about the uploaded document."
    ),
]

for column, feature in zip(feature_columns, features):
    with column:
        st.markdown(
            f"""
            <div class="feature-card">
                <div class="feature-icon">{feature[0]}</div>
                <div class="feature-title">{feature[1]}</div>
                <div class="feature-description">{feature[2]}</div>
            </div>
            """,
            unsafe_allow_html=True
        )


# ==========================================================
# 7. PDF UPLOAD - EXISTING BACKEND LOGIC UNCHANGED
# ==========================================================

st.markdown('<div id="analysis-workspace"></div>', unsafe_allow_html=True)

st.markdown(
    """
    <div class="section-label">WORKSPACE / 01</div>
    <h2 style="margin-top:5px;">Document Analysis Workspace</h2>
    <div class="section-description">
        Upload a PDF to begin your document intelligence workflow.
    </div>
    """,
    unsafe_allow_html=True
)

uploaded_file = st.file_uploader(
    "Choose a PDF document to analyze",
    type=["pdf"],
    help="Upload a PDF containing selectable text."
)

if uploaded_file is not None:
    new_file_name = uploaded_file.name

    # Existing document processing logic
    if new_file_name != st.session_state.document_name:
        try:
            pdf_bytes = uploaded_file.getvalue()
            extracted_pages = []

            with pymupdf.open(
                stream=pdf_bytes,
                filetype="pdf"
            ) as pdf:
                for page_number, page in enumerate(pdf, start=1):
                    page_text = page.get_text("text").strip()

                    extracted_pages.append({
                        "page": page_number,
                        "text": page_text
                    })

            full_text = "\n\n".join(
                f"[Page {item['page']}]\n{item['text']}"
                for item in extracted_pages
                if item["text"]
            )

            st.session_state.document_name = new_file_name
            st.session_state.document_pages = extracted_pages
            st.session_state.document_text = full_text
            st.session_state.analysis = None
            st.session_state.chat_history = []

        except Exception as e:
            st.error(f"Could not read the PDF: {e}")

    if st.session_state.document_name == new_file_name:
        total_pages = len(st.session_state.document_pages)

        pages_with_text = sum(
            1 for item in st.session_state.document_pages
            if item["text"]
        )

        st.success(f"Document ready: {new_file_name}")

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Pages", total_pages)
        col2.metric("Pages With Text", pages_with_text)
        col3.metric(
            "Extracted Characters",
            f"{len(st.session_state.document_text):,}"
        )

        if not st.session_state.document_text:
            st.warning(
                "No selectable text was found. "
                "This PDF may be scanned and require OCR."
            )
        else:
            with st.expander("Preview Extracted Document Text"):
                st.text(st.session_state.document_text[:5000])

            if len(st.session_state.document_text) > 40000:
                st.warning(
                    "This starter version sends up to 40,000 "
                    "characters to the AI. Some document content "
                    "may not be included."
                )


# ==========================================================
# 8. AUTOMATIC DOCUMENT ANALYSIS
#    EXISTING AI LOGIC UNCHANGED
# ==========================================================

st.divider()

st.markdown(
    """
    <div class="section-label">INTELLIGENCE ENGINE / 02</div>
    <h2 style="margin-top:5px;">AI Document Analysis</h2>
    <div class="section-description">
        Generate a structured report from your uploaded document.
    </div>
    """,
    unsafe_allow_html=True
)

if st.session_state.document_text:
    if st.button(
        "✦  Analyze Document",
        type="primary",
        width="stretch"
    ):
        system_prompt = """
You are an expert AI Document Analyst.

Write in simple English only.
Analyze the supplied document carefully.
Do not invent facts, amounts, dates, rules, or page numbers.
Clearly separate document facts from assumptions.
Explain formulas and calculations step by step.
Flag contradictions and missing information.
If something cannot be verified, say so.

Return one valid JSON object with these keys:
{
  "document_type": "",
  "purpose": "",
  "executive_summary": "",
  "key_points": [
    {"point": "", "pages": []}
  ],
  "important_dates": [
    {"date": "", "context": "", "pages": []}
  ],
  "entities_and_amounts": [
    {"entity": "", "context": "", "pages": []}
  ],
  "rules_and_conditions": [
    {"rule": "", "pages": []}
  ],
  "calculation_analysis": [
    {
      "calculation_name": "",
      "inputs": "",
      "formula": "",
      "steps": "",
      "document_result": "",
      "verified_result": "",
      "status": "Not independently verified",
      "explanation": "",
      "pages": []
    }
  ],
  "missing_information": [
    {"item": "", "why_needed": "", "pages": []}
  ],
  "inconsistencies": [
    {"issue": "", "evidence": "", "pages": []}
  ],
  "action_items": [
    {"action": "", "reason": ""}
  ]
}

Return JSON only.
"""

        with st.spinner("Analyzing your document..."):
            try:
                result = ask_ai(
                    system_prompt,
                    (
                        "Analyze this PDF text. The page labels are "
                        "included in the text. Use only supported "
                        "page references.\n\n"
                        + st.session_state.document_text[:40000]
                    ),
                    max_tokens=5000,
                    json_mode=True
                )
                result = result.strip()

                if result.startswith("```"):
                    result = result.split("\n", 1)[1]
                    if result.endswith("```"):
                        result = result[:-3].strip()

                
                st.session_state.analysis = json.loads(result)
                st.session_state.chat_history = []

            except json.JSONDecodeError as e:
                st.error(f"JSON parsing failed: {e}")
                st.text("AI response received:")
                st.code(result[:3000])
                
            except Exception as e:
                st.error(f"Analysis failed: {e}")

else:
    st.info("Upload a PDF above to enable document analysis.")


# ==========================================================
# 9. ANALYSIS REPORT - SAME BACKEND DATA
# ==========================================================

analysis = st.session_state.analysis

if analysis:
    st.markdown(
        '<div id="analysis-report"></div>',
        unsafe_allow_html=True
    )

    st.divider()

    st.markdown(
        """
        <div class="section-label">YOUR RESULTS / 03</div>
        <h2 style="margin-top:5px;">Document Intelligence Report</h2>
        <div class="section-description">
            Findings generated from your uploaded PDF.
        </div>
        """,
        unsafe_allow_html=True
    )

    st.success("Document analysis completed.")

    st.subheader("2. Document Overview")

    st.write(
        "**Document type:**",
        analysis.get("document_type", "Not specified")
    )

    st.write(
        "**Purpose:**",
        analysis.get("purpose", "Not specified")
    )

    st.markdown("#### Executive Summary")
    st.write(analysis.get("executive_summary", ""))

    st.subheader("3. Key Points")

    for item in analysis.get("key_points", []):
        st.markdown(
            f"- {item.get('point', '')} "
            f"(Pages: {item.get('pages', [])})"
        )

    st.subheader("4. Important Dates")

    for item in analysis.get("important_dates", []):
        st.markdown(
            f"- **{item.get('date', '')}:** "
            f"{item.get('context', '')} "
            f"(Pages: {item.get('pages', [])})"
        )

    st.subheader("5. Entities and Amounts")

    for item in analysis.get("entities_and_amounts", []):
        st.markdown(
            f"- **{item.get('entity', '')}:** "
            f"{item.get('context', '')} "
            f"(Pages: {item.get('pages', [])})"
        )

    st.subheader("6. Rules and Conditions")

    for item in analysis.get("rules_and_conditions", []):
        st.markdown(
            f"- {item.get('rule', '')} "
            f"(Pages: {item.get('pages', [])})"
        )

    st.subheader("7. Calculation and Formula Analysis")

    for item in analysis.get("calculation_analysis", []):
        with st.expander(
            item.get("calculation_name", "Calculation")
        ):
            st.write(
                "**Inputs:**",
                item.get("inputs", "Not specified")
            )

            st.write(
                "**Formula:**",
                item.get("formula", "Not specified")
            )

            st.write(
                "**Steps:**",
                item.get("steps", "Not specified")
            )

            st.write(
                "**Result in document:**",
                item.get("document_result", "Not specified")
            )

            st.write(
                "**Verification status:**",
                item.get("status", "Not independently verified")
            )

            st.write(
                "**Verified result:**",
                item.get("verified_result", "Not independently verified")
            )

            st.write(item.get("explanation", ""))
            st.caption(f"Pages: {item.get('pages', [])}")

    st.subheader("8. Missing Information")

    for item in analysis.get("missing_information", []):
        st.markdown(
            f"- **{item.get('item', '')}:** "
            f"{item.get('why_needed', '')}"
        )

    st.subheader("9. Inconsistencies and Possible Errors")

    for item in analysis.get("inconsistencies", []):
        st.markdown(f"- **Issue:** {item.get('issue', '')}")
        st.write("Evidence:", item.get("evidence", "Not specified"))
        st.caption(f"Pages: {item.get('pages', [])}")

    st.subheader("10. Suggested Actions")

    for item in analysis.get("action_items", []):
        st.markdown(
            f"- **{item.get('action', '')}:** "
            f"{item.get('reason', '')}"
        )

    report_json = json.dumps(
        analysis,
        indent=2,
        ensure_ascii=False
    )

    st.download_button(
        "⬇  Download Analysis Report (JSON)",
        data=report_json,
        file_name="document_analysis_report.json",
        mime="application/json",
        width="stretch"
    )


# ==========================================================
# 10. FOLLOW-UP AI ASSISTANT
#     EXISTING CHAT LOGIC UNCHANGED
# ==========================================================

st.markdown(
    '<div id="follow-up-assistant"></div>',
    unsafe_allow_html=True
)

st.divider()

st.markdown(
    """
    <div class="section-label">CONVERSATIONAL INTELLIGENCE / 04</div>
    <h2 style="margin-top:5px;">Ask Your Document</h2>
    <div class="section-description">
        Continue the conversation about any section, formula,
        rule or finding in your PDF.
    </div>
    """,
    unsafe_allow_html=True
)

if st.session_state.document_text:

    for message in st.session_state.chat_history:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    user_question = st.chat_input(
        "Ask anything about your document..."
    )

    if user_question:
        st.session_state.chat_history.append({
            "role": "user",
            "content": user_question
        })

        with st.chat_message("user"):
            st.markdown(user_question)

        with st.chat_message("assistant"):
            with st.spinner("Finding the answer..."):
                try:
                    report_context = ""

                    if st.session_state.analysis:
                        report_context = (
                            "\n\nPREVIOUS ANALYSIS REPORT:\n"
                            + json.dumps(
                                st.session_state.analysis,
                                ensure_ascii=False
                            )[:12000]
                        )

                    answer = ask_ai(
                        """
You are an AI Document Analyst.
Answer in simple English only.
Use the supplied PDF as your main source.
Use the previous report if it helps.
Explain calculations step by step.
Never invent facts, amounts, or page numbers.
If information is missing, clearly say so.
Distinguish document facts from calculations and assumptions.
Mention page numbers only when supported by the supplied text.
""",
                        (
                            "PDF CONTENT:\n"
                            + st.session_state.document_text[:40000]
                            + report_context
                            + "\n\nQUESTION:\n"
                            + user_question
                        ),
                        max_tokens=2000
                    )

                    st.markdown(answer)

                    st.session_state.chat_history.append({
                        "role": "assistant",
                        "content": answer
                    })

                except Exception as e:
                    st.error(f"Could not answer your question: {e}")

else:
    st.info("Upload a PDF first to ask follow-up questions.")


# ==========================================================
# 11. PROFESSIONAL COMPANY FOOTER - FRONTEND ONLY
# ==========================================================

st.markdown(
    """
    <div class="custom-footer" id="platform-footer">
        <div class="footer-brand">
            AI DOCUMENT INTELLIGENCE
        </div>
        <div class="footer-copy" style="margin-top:8px;">
            Intelligent document analysis for better business decisions.<br>
            Powered by AI · Built for business insights
        </div>
        <div style="margin-top:15px;">
            <span class="footer-badge">● AI WORKSPACE</span>
            &nbsp;
            <span class="footer-badge">DOCUMENT ANALYTICS</span>
        </div>
        <div class="footer-copy" style="margin-top:20px;">
            © 2026 AI Document Intelligence Platform
            &nbsp;|&nbsp; Internal Analytics Workspace
        </div>
    </div>
    """,
    unsafe_allow_html=True
)
