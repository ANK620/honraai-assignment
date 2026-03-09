import streamlit as st

st.sidebar.title("HONRAAI")
st.sidebar.write("one step at a time")

st.title("Chat with HonraAI")
# Session Stats
st.sidebar.subheader("Session Stats")
st.sidebar.write("Messages: 1")
st.sidebar.write("Total: 1")
# Controls
st.sidebar.subheader("Controls")

# Accent dropdown
accent = st.sidebar.selectbox(
    "Accent",
    ["Nigeria", "USA", "UK"]
)

# Temperature slider
temperature = st.sidebar.slider(
    "Model Temperature",
    0.0, 2.0, 1.2
)# Main chat area
st.title("💬 Chat with HonraAI")

# Chat messages
st.chat_message("user").write("Hello")

st.chat_message("assistant").write(
    "Hello there! I'm HonraAI, your friendly assistant specializing in heart health. "
    "I'm here to help you with questions about heart conditions and risk factors. "
    "How can I assist you today?"
)# Input box
user_input = st.chat_input("Message HonraAI")

if user_input:
    st.chat_message("user").write(user_input)
    st.chat_message("assistant").write("This is a demo response.")
    
    