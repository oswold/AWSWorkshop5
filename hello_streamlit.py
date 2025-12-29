import streamlit as st

# Set page configuration
st.set_page_config(
    page_title="Hello World App",
    page_icon="👋",
    layout="centered"
)

# Main title
st.title("Hello World! 👋")

# Welcome message
st.write("Welcome to your first Streamlit application!")

# Interactive elements
name = st.text_input("What's your name?", placeholder="Enter your name here...")

if name:
    st.success(f"Hello, {name}! Nice to meet you!")

# Add some basic widgets
st.subheader("Try these interactive elements:")

# Slider
age = st.slider("How old are you?", 0, 100, 25)
st.write(f"You are {age} years old")

# Select box
favorite_color = st.selectbox(
    "What's your favorite color?",
    ["Red", "Green", "Blue", "Yellow", "Purple", "Orange"]
)
st.write(f"Your favorite color is {favorite_color}")

# Button
if st.button("Click me!"):
    st.balloons()
    st.write("🎉 Thanks for clicking!")

# Sidebar
st.sidebar.title("Sidebar")
st.sidebar.write("This is a sidebar where you can add additional controls.")

# Footer
st.markdown("---")
st.markdown("Built with ❤️ using Streamlit")