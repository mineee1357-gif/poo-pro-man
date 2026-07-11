import streamlit as st

# Page Settings
st.set_page_config(
    page_title="My Introduction",
    page_icon="👋",
    layout="centered"
)

# Title
st.title("👋 Hello!")
st.header("Welcome to My Streamlit Page")

# Introduction
st.write("""
### About Me

Hi! My name is **Your Name**.

I am interested in:
- 💻 Python Programming
- 📊 Data Analysis
- 🤖 Artificial Intelligence
- 📚 Continuous Learning

I enjoy solving problems and building useful applications with Python.
This is my first Streamlit introduction page uploaded to GitHub.
""")

# Skills
st.subheader("🛠️ Skills")
st.write("""
- Python
- Streamlit
- Git & GitHub
- Data Visualization
""")

# Contact
st.subheader("📫 Contact")
st.write("""
- GitHub: https://github.com/your-github-id
- Email: your_email@example.com
""")

# Footer
st.success("Thanks for visiting my page! 😊")
