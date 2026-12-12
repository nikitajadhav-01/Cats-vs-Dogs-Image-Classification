
import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import Image

# Page configuration
st.set_page_config(
    page_title="Cats vs Dogs Classifier",
    page_icon="🐱",
    layout="centered"
)

st.title("🐱 Cats vs Dogs Image Classification")
st.write("Upload an image and let the CNN model predict whether it is a Cat or Dog.")

# Load trained model
@st.cache_resource
def load_model():
    return tf.keras.models.load_model("improved_cnn_model.keras")

model = load_model()

# Upload image
uploaded_file = st.file_uploader(
    "Upload a Cat or Dog Image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    image = Image.open(uploaded_file).convert("RGB")

    st.image(image, caption="Uploaded Image", use_container_width=True)

    # Preprocessing (same as training)
    image = image.resize((128, 128))
    img_array = np.array(image, dtype=np.float32) / 255.0
    img_array = np.expand_dims(img_array, axis=0)

    if st.button("Predict"):

        prediction = model.predict(img_array, verbose=0)[0][0]

        if prediction > 0.5:
            result = "Dog 🐶"
            confidence = prediction * 100
        else:
            result = "Cat 🐱"
            confidence = (1 - prediction) * 100

        st.success(f"Prediction: {result}")
        st.metric("Confidence", f"{confidence:.2f}%")
