import streamlit as st
import google.generativeai as genai

# -------------------------------
# CONFIGURATION
# -------------------------------
st.set_page_config(page_title="Gemini RAG App", page_icon="🤖", layout="centered")
st.title("🤖 Prompt engineering using Gemini")

# Gemini API Key input
api_key = st.text_input("🔑 Enter your Gemini API Key", type="password")

# Safe text extractor for Gemini responses
def extract_text(response):
    """
    Safely extract text from Gemini API response.
    Avoids 'response.text' crash when empty.
    """
    try:
        if response.text:
            return response.text.strip()
    except:
        pass

    # Fallback: manually extract from candidates
    if hasattr(response, "candidates") and response.candidates:
        for candidate in response.candidates:
            if hasattr(candidate, "content") and candidate.content.parts:
                return "".join(
                    [p.text for p in candidate.content.parts if hasattr(p, "text")]
                ).strip()

    return "⚠️ No text returned by Gemini."


# If API key is provided
if api_key:
    genai.configure(api_key=api_key)

    # Simple retriever function
    def retriever_info(query):
        # Replace with actual vector DB or documents
        return "Explain about India's sports"

    # Main RAG function
    def rag_query(query):
        retrieved_info = retriever_info(query)
        augmented_prompt = f"User query: {query}\nRetrieved information: {retrieved_info}\nAnswer clearly."

        model = genai.GenerativeModel("gemini-2.5-flash-lite")

        response = model.generate_content(
            augmented_prompt,
            generation_config={
                "temperature": 0.7,
                "max_output_tokens": 500,
                "top_p": 1
            }
        )
        return extract_text(response)

    # -------------------------------
    # UI Section
    # -------------------------------
    query = st.text_area("💬 Ask a question:", "I am Bot")

    if st.button("🔍 Generate Response"):
        if not query.strip():
            st.warning("Please enter a query first.")
        else:
            with st.spinner("Generating response..."):
                try:
                    answer = rag_query(query)
                    st.success("✅ Response Generated!")
                    st.markdown(f"**Answer:**\n\n{answer}")
                except Exception as e:
                    st.error(f"❌ Error: {e}")

else:
    st.info("Please enter your Gemini API key to start.")

# -------------------------------
# Footer
# -------------------------------
st.markdown("---")
st.caption("Built with ❤️ using Streamlit + Google Gemini API")
