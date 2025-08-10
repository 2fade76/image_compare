import streamlit as st
from PIL import Image
import imagehash

st.title("Image Similarity Checker")

st.write("Upload two images to compare their similarity.")

img1_file = st.file_uploader("Upload First Image", type=["png", "jpg", "jpeg"], key="img1")
img2_file = st.file_uploader("Upload Second Image", type=["png", "jpg", "jpeg"], key="img2")

if img1_file and img2_file:
    img1 = Image.open(img1_file)
    img2 = Image.open(img2_file)

    st.image([img1, img2], caption=["First Image", "Second Image"], use_column_width=True)

    # Compute similarity
    hash1 = imagehash.average_hash(img1)
    hash2 = imagehash.average_hash(img2)
    similarity = 100 - (hash1 - hash2) / len(hash1.hash) ** 2 * 100

    st.metric("Similarity (%)", f"{similarity:.2f}")
