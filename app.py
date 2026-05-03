import streamlit as st

st.title("Simple AI Chatbot 🤖")

user_input = st.text_input("You:")

if user_input:
    if user_input.lower() == "hi":
        st.write("Bot: Hello! எப்படி இருக்கீங்க?")
    elif user_input.lower() == "how are you":
        st.write("Bot: I'm fine! 😊")
    elif user_input.lower() == "bye":
        st.write("Bot: Goodbye! 👋")
    else:
        st.write("Bot: Sorry, I didn't understand 😅")