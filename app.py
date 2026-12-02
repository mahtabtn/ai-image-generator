
import os
import base64
import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(
    page_title="AI Image Generator",
    page_icon="🎨",
    layout="centered"
)

st.title("🎨 AI Image Generator")
st.write("Create images from your text prompts.")

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    st.error("OpenAI API key is not configured.")
    st.stop()

client = OpenAI(api_key=api_key)

prompt = st.text_area(
    "Describe the image you want:",
    placeholder="A futuristic city at sunset..."
)

quality = st.selectbox(
    "Image quality",
    ["low", "medium", "high"]
)

if st.button("Generate Image"):
    if not prompt.strip():
        st.warning("Please enter a prompt.")
    else:
        try:
            with st.spinner("Generating image..."):
                result = client.images.generate(
                    model="gpt-image-2.6-flare",
                    prompt=prompt,
                    size="1024x1024",
                    quality=quality,
                    n=1
                )

                image_data = base64.b64decode(
                    result.data[0].b64_json
                )

            st.image(
                image_data,
                caption="Generated Image",
                use_container_width=True
            )

            st.download_button(
                label="Download Image",
                data=image_data,
                file_name="generated_image.png",
                mime="image/png"
            )

        except Exception as error:
            st.error(f"Generation failed: {error}")
