import streamlit as st

import tensorflow as tf

import numpy as np

from PIL import Image

import matplotlib.pyplot as plt


# Load trained model

model = tf.keras.models.load_model(

    "models/ann_digit_model.keras"

)


st.title("Handwritten Digit Recognition")

st.write("Upload a handwritten digit image.")


uploaded_file = st.file_uploader(

    "Upload Image",

    type=["png", "jpg", "jpeg"]

)


if uploaded_file is not None:

    image = Image.open(uploaded_file).convert("L")

    image = image.resize((28, 28))

    image_array = np.array(image)

    # Invert if the image has a white background
    if image_array.mean() > 127:

        image_array = 255 - image_array

    image_array = image_array.astype("float32") / 255.0

    image_array = image_array.reshape(1, 784)

    prediction = model.predict(image_array)

    predicted_digit = np.argmax(prediction)

    confidence = np.max(prediction) * 100

    st.image(

        Image.fromarray(

            (image_array.reshape(28, 28) * 255).astype("uint8")

        ),

        caption="Processed Image",

        width=200

    )

    st.success(f"Predicted Digit: {predicted_digit}")

    st.write(f"Confidence: {confidence:.2f}%")