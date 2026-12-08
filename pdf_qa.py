import streamlit as st
from pypdf import PdfReader
from google import genai

st.set_page_config(page_title="AI Document & Notes Q&A", layout="centered")
st.title("AI Document & Notes Q&A Assistant")
st.caption("Upload study notes or PDF manuals and ask grounded questions.")

api_key = st.sidebar.text_input("Enter Gemini API Key", type="password")
uploaded_file = st.file_uploader("Upload a PDF file", type=["pdf"])

if uploaded_file:
    reader = PdfReader(uploaded_file)
    full_text = "\n".join([page.extract_text() or "" for page in reader.pages])
    st.success(f"Loaded {len(reader.pages)} pages ({len(full_text)} characters).")

    question = st.text_input("Ask a question based on this PDF:")
    if st.button("Get Answer"):
        if not api_key:
            st.warning("Please enter your Gemini API Key in the left sidebar.")
        elif not question.strip():
            st.warning("Please type a question first.")
        else:
            with st.spinner("Searching document and generating answer..."):
                client = genai.Client(api_key=api_key)
                prompt = f"""Answer the question strictly using ONLY the document text below.
If the answer is not present in the document, reply: "Not mentioned in the uploaded document."

Document Text:
{full_text[:30000]}

Question: {question}"""
                response = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=prompt,
                )
                st.markdown("### Answer")
                st.write(response.text)
