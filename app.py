import streamlit as st
from utils.pdf_extractor import extract_text_from_pdf

st.set_page_config(
    page_title="AI Study Assistant",
    page_icon="🎓",
    layout="centered"
)

st.title("🎓 AI Study Assistant")
st.write("Upload your study material and let AI generate summaries, flashcards and quizzes!")

st.divider()

# Input method selection
input_method = st.radio(
    "How would you like to input your study material?",
    ["📄 Upload PDF", "✏️ Paste Text"],
    horizontal=True
)

study_text = None

if input_method == "📄 Upload PDF":
    uploaded_file = st.file_uploader(
        "Upload your PDF",
        type=["pdf"],
        help="Upload a PDF of your lecture notes or textbook chapter"
    )
    if uploaded_file:
        with st.spinner("Extracting text from PDF..."):
            text, error = extract_text_from_pdf(uploaded_file)
            if error:
                st.error(f"Could not read PDF: {error}")
            else:
                study_text = text
                st.success(f"✅ PDF loaded successfully! ({len(text.split())} words extracted)")
                with st.expander("Preview extracted text"):
                    st.write(text[:1000] + "..." if len(text) > 1000 else text)

elif input_method == "✏️ Paste Text":
    study_text = st.text_area(
        "Paste your study notes here",
        placeholder="Paste your lecture notes, textbook content, or any study material...",
        height=300
    )
    if study_text:
        st.success(f"✅ Text loaded! ({len(study_text.split())} words)")

# Store in session state for other pages
if study_text:
    st.session_state.study_text = study_text
    st.divider()
    st.subheader("What would you like to generate?")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.info("📝 **Summary**\nCondensed key points from your material")
    with col2:
        st.info("🃏 **Flashcards**\nQuestion & answer cards for revision")
    with col3:
        st.info("✅ **Quiz**\nMultiple choice questions to test yourself")
    st.success("👈 Select a tool from the sidebar to get started!")