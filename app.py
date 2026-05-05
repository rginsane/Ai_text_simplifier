import streamlit as st
from transformers import pipeline

# Load model once
@st.cache_resource
@st.cache_resource
def load_model():
    return pipeline(
        "text-generation",
        model="TinyLlama/TinyLlama-1.1B-Chat-v1.0"
    )
generator = load_model()

# Page settings
st.set_page_config(page_title="AI Text Simplifier", layout="wide")

# Title
st.title("🧠 AI Text Simplifier")
st.write("Convert complex text into simple language with smart word suggestions.")

# Input
text = st.text_area("Enter your text:", height=150)

# Button
if st.button("Simplify"):

    if text.strip() == "":
        st.warning("Please enter some text.")

    else:
        # Step 1: Simplify text
        prompt1 = f"""Rewrite the following sentence in simple English by replacing difficult words with their best simpler alternatives. After the simplified sentence, add a short note explaining which specific words were replaced and what they were replaced with. Do NOT repeat the original sentence. Do NOT give a long explanation. Keep the note short and precise.

Original Text: {text}

Simplified Text:"""

        with st.spinner("Processing..."):
            # Added truncation=True for long inputs and num_return_sequences=1
            result1 = generator(prompt1, max_new_tokens=150, truncation=True, num_return_sequences=1)[0]["generated_text"]

        simplified = result1.strip()
        # Robust cleanup for chat model responses
        if simplified.startswith(prompt1.strip()):
            simplified = simplified[len(prompt1.strip()):].strip()

        common_chat_starters = [
            "Here is the simplified sentence:",
            "Simplified:",
            "The simplified version is:",
            "I have simplified the sentence as follows:",
            "Here's a simpler version:",
            "Here is the simplified version of the text:",
            "Simplified Text:"
        ]
        for starter in common_chat_starters:
            if simplified.lower().startswith(starter.lower()):
                simplified = simplified[len(starter):].strip()

        # Fallback if cleanup leaves it empty or too similar
        if not simplified or simplified.lower() == text.lower() or len(simplified.split()) < len(text.split()) / 2:
            simplified = "Could not provide a clear simplified version. The input might already be simple, or the model struggled."


        # Display
        st.markdown("### ✅ Simplified Text")
        st.success(simplified)
