# ANN Handwritten Digit Recognition

## Project Overview

This project implements a Handwritten Digit Recognition system using an Artificial Neural Network (ANN) with TensorFlow and Keras.

The model is trained on the MNIST dataset, which contains 70,000 grayscale images of handwritten digits ranging from 0 to 9.

The objective is to build a deep learning model that can accurately recognize and classify handwritten digits.

## Project Objectives

- Understand Artificial Neural Networks (ANN).
- Perform image preprocessing and normalization.
- Build a neural network using TensorFlow/Keras.
- Train and evaluate a deep learning classification model.
- Predict handwritten digits from input images.

## Dataset

**MNIST Dataset**

- Total images: 70,000
- Training images: 60,000
- Testing images: 10,000
- Image dimensions: 28 × 28 pixels
- Color format: Grayscale
- Classes: 10 (Digits 0–9)

## Technologies Used

- Python
- TensorFlow
- Keras
- NumPy
- Matplotlib
- Scikit-learn
- Jupyter Notebook

## Project Workflow

1. Import required libraries.
2. Load the MNIST dataset.
3. Explore and visualize sample images.
4. Preprocess the image data.
5. Normalize pixel values.
6. Flatten images into one-dimensional arrays.
7. Build the Artificial Neural Network.
8. Compile the model using an optimizer and loss function.
9. Train the model.
10. Evaluate model performance.
11. Visualize training and validation accuracy.
12. Predict handwritten digits.

## Neural Network Architecture

The ANN model consists of:

- Input Layer: 784 neurons (28 × 28 pixels).
- Hidden Layer: Dense layer with ReLU activation.
- Output Layer: 10 neurons with Softmax activation.

## Model Evaluation

The model is evaluated using:

- Training Accuracy
- Testing Accuracy
- Loss
- Confusion Matrix
- Classification Report

## Installation

Clone the repository:

```bash
git clone https://github.com/nivetha-engineer/ANN-Handwritten-Digit-Recognition.git
```

Navigate to the project directory:

```bash
cd ANN-Handwritten-Digit-Recognition
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Project

Open Jupyter Notebook:

```bash
jupyter notebook
```

Run the notebook cells sequentially to train and evaluate the ANN model.

## Future Improvements

- Implement Convolutional Neural Networks (CNN).
- Improve model accuracy through hyperparameter tuning.
- Build an interactive digit prediction application using Streamlit.
- Deploy the trained model as a web application.

## Author

**Nivetha**

GitHub: [nivetha-engineer](https://github.com/nivetha-engineer)

## License

This project is available for educational and learning purposes.
