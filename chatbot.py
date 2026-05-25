import streamlit as st
import google.generativeai as genai

# Configure API key
genai.configure(api_key="AIzaSyBGT8ObI1xe8vVJbd7ruMcilQAbK_XtEG8")

# Load Gemini model
model = genai.GenerativeModel("gemini-3.1-flash-lite")

# Streamlit page title
st.title("Gemini Chatbot")

# Store chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display old messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
prompt = st.chat_input("Ask something...")

if prompt:
    # Save user message
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)

    # Gemini response
    response = model.generate_content(prompt)

    reply = response.text

    # Display assistant message
    with st.chat_message("assistant"):
        st.markdown(reply)

    # Save assistant message
    st.session_state.messages.append(
        {"role": "assistant", "content": reply}
    )