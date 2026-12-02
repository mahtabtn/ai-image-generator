
import streamlit as st

st.set_page_config(
    page_title="AI Image Generator",
    page_icon="🎨"
)

st.title("🎨 AI Image Generator")

st.write(
    "Welcome to your AI image generation platform."
)

prompt = st.text_area(
    "Describe your desired image:",
    placeholder="A futuristic city at sunset..."
)

style = st.selectbox(
    "Choose image style",
    [
        "Realistic",
        "Cinematic",
        "Anime",
        "Digital Art",
        "3D Render"
    ]
)

if st.button("Generate Image"):
    if prompt.strip():
        st.info(
            "Your image request is ready!"
        )
        st.write("Prompt:", prompt)
        st.write("Style:", style)
        st.warning(
            "Image generation engine "
            "will be connected in the next step."
        )
    else:
        st.error("Please enter a prompt.")

