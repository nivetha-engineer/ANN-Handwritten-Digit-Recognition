# ANN Handwritten Digit Recognition

## Project Overview

This project implements an Artificial Neural Network (ANN) using TensorFlow and Keras to recognize handwritten digits from 0 to 9.

The model is trained on the MNIST dataset, which contains 70,000 grayscale handwritten digit images.

The objective is to build a deep learning model that can accurately classify handwritten digit images into one of ten classes (0–9).

The trained model is also deployed using Streamlit, allowing users to upload handwritten digit images and receive predictions.

## Problem Statement

Handwritten digit recognition is a multi-class classification problem.

The goal is to develop an ANN model that learns patterns from handwritten digit images and predicts the correct digit.

## Dataset

**Dataset:** MNIST (Modified National Institute of Standards and Technology)

- Total images: 70,000
- Training images: 60,000
- Testing images: 10,000
- Image dimensions: 28 × 28 pixels
- Color format: Grayscale
- Number of classes: 10 (0–9)

Dataset source: TensorFlow Keras MNIST Dataset.

## Technologies Used

- Python
- NumPy
- Pandas
- Matplotlib
- Seaborn
- TensorFlow
- Keras
- Scikit-learn
- Streamlit
- Pillow

## Project Workflow

1. Data Collection
2. Exploratory Data Analysis (EDA)
3. Data Preprocessing
4. Image Flattening
5. Pixel Normalization
6. Train, Validation and Test Split
7. ANN Model Architecture
8. Model Compilation
9. Model Training
10. Model Evaluation
11. Model Saving
12. Streamlit Deployment

## Data Preprocessing

The following preprocessing techniques were applied:

- Flattened 28 × 28 images into 784-dimensional feature vectors.
- Converted pixel values from integers to floating-point numbers.
- Normalized pixel values from the range 0–255 to 0–1.
- Split training data into training and validation datasets.

## ANN Architecture

The Artificial Neural Network consists of the following layers:

| Layer | Neurons | Activation Function |
|---|---:|---|
| Input Layer | 784 | - |
| Hidden Layer 1 | 256 | ReLU |
| Dropout | 20% | - |
| Hidden Layer 2 | 128 | ReLU |
| Dropout | 20% | - |
| Hidden Layer 3 | 64 | ReLU |
| Output Layer | 10 | Softmax |

### Model Configuration

- Optimizer: Adam
- Loss Function: Sparse Categorical Crossentropy
- Evaluation Metric: Accuracy
- Batch Size: 64
- Maximum Epochs: 30
- Early Stopping: Enabled

## Model Evaluation

The model performance is evaluated using:

- Accuracy
- Precision
- Recall
- F1-score
- Confusion Matrix
- Training and Validation Accuracy
- Training and Validation Loss

Actual test results should be added after model training.

## Model Deployment

The trained ANN model is deployed using Streamlit.

Users can upload a handwritten digit image through the web application.

The application:

1. Accepts an image upload.
2. Converts the image to grayscale.
3. Resizes it to 28 × 28 pixels.
4. Normalizes pixel values.
5. Passes the processed image to the trained ANN model.
6. Displays the predicted digit and confidence score.

## Project Structure

```text
ANN-Handwritten-Digit-Recognition/
│
├── notebooks/
│   └── digit_recognition.ipynb
│
├── models/
│   └── ann_digit_model.keras
│
├── app.py
│
├── requirements.txt
│
├── README.md
│
└── .gitignore
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/nivetha-engineer/ANN-Handwritten-Digit-Recognition.git
```

### 2. Navigate to the project directory

```bash
cd ANN-Handwritten-Digit-Recognition
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Streamlit application

```bash
streamlit run app.py
```

## Future Improvements

- Experiment with different ANN architectures.
- Perform hyperparameter tuning.
- Compare ANN and CNN performance.
- Improve image preprocessing.
- Enhance prediction accuracy on real-world handwritten images.
- Deploy the application online.

## Key Learning Outcomes

Through this project, I gained practical experience in:

- Understanding Artificial Neural Networks.
- Image preprocessing and normalization.
- Forward propagation and backpropagation.
- Activation functions such as ReLU and Softmax.
- Loss functions and optimizers.
- Model training and evaluation.
- Overfitting prevention using Dropout and Early Stopping.
- Deep learning model deployment using Streamlit.

## Author

**Nivetha**

GitHub: https://github.com/nivetha-engineer

---

If you find this project useful, feel free to explore the repository.
