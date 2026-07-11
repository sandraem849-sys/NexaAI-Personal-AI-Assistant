import os
import streamlit as st
import google.generativeai as genai

# Read API key
api_key = os.getenv("GEMINI_KEY")

if not api_key:
    st.error("API Key not found! Please set GEMINI_KEY.")
    st.stop()

# Configure Gemini
genai.configure(api_key=api_key)

# Use a model that is available in the current SDK
# If gemini-2.0-flash does not work in your account, try gemini-2.5-flash.
model = genai.GenerativeModel("gemini-2.5-flash")

st.title("NexaAI – Personal AI Assistant")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Show previous messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# User input
if prompt := st.chat_input("Ask me something..."):
    # Save user message
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    try:
        # Generate response
        response = model.generate_content(prompt)

        # Safely extract text
        answer = response.text if hasattr(response, "text") else "No response generated."

        with st.chat_message("assistant"):
            st.markdown(answer)

        # Save assistant message
        st.session_state.messages.append(
            {"role": "assistant", "content": answer}
        )

    except Exception as e:
        st.error(f"Error: {e}")