# 🐱 Cats vs Dogs Image Classification

## 📌 Project Overview

This Deep Learning project uses Convolutional Neural Networks (CNN) to classify images into two categories: Cats and Dogs.

The project uses Data Augmentation to improve model generalization and classification performance. It also includes an interactive Streamlit web application for real-time image prediction.

## 🎯 Project Objectives

- Build a CNN model for image classification.
- Apply image preprocessing and data augmentation.
- Train and compare two CNN models.
- Evaluate model performance.
- Develop and deploy an interactive Streamlit web application.

## 📂 Dataset

- **Dataset:** Cats vs Dogs
- **Source:** TensorFlow Datasets
- **Image Size:** 128 × 128
- **Color Channels:** RGB
- **Classes:** Cat and Dog

## 🛠️ Technologies Used

- Python
- TensorFlow
- Keras
- Convolutional Neural Networks (CNN)
- TensorFlow Datasets
- NumPy
- Pandas
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Pillow

## 🧠 Models Developed

### 1. Original CNN

- Three Convolutional layers
- Max Pooling layers
- Flatten layer
- Dense layer
- Dropout layer
- Sigmoid output layer

### 2. Improved CNN with Data Augmentation

- CNN architecture with Data Augmentation
- Random Horizontal Flip
- Random Rotation
- Random Zoom
- Dropout for regularization

## 📊 Model Performance

| Model | Validation Accuracy | Validation Loss |
|---|---:|---:|
| Original CNN | 81.10% | 0.4364 |
| Improved CNN | 82.67% | 0.3961 |

The Improved CNN achieved 82.67% validation accuracy, outperforming the Original CNN.

## ✨ Project Features

- Image preprocessing and resizing
- CNN model training
- Data Augmentation
- Model evaluation
- Accuracy and Loss visualization
- Confusion Matrix
- Classification Report
- Original vs Improved CNN comparison
- Single image prediction
- Interactive Streamlit web application
- Prediction confidence score

## 🚀 Streamlit Application

The application allows users to:

1. Upload a Cat or Dog image.
2. Get predictions using the Improved CNN model.
3. View the predicted class and confidence score.

### 🌐 Live Demo

**[Click Here to Try Cats vs Dogs Classifier](PASTE_YOUR_STREAMLIT_APP_URL_HERE)**

### Run Locally

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

## 📁 Project Structure

```text
Cats-vs-Dogs-Image-Classification/
│
├── app.py
├── Cats_vs_Dogs_Classification - Copy.ipynb
├── deep_learning_model.keras
├── improved_cnn_model.keras
├── README.md
└── requirements.txt
```

## 💾 Saved Models

- `deep_learning_model.keras` - Original CNN model
- `improved_cnn_model.keras` - Improved CNN model with Data Augmentation

## 👩‍💻 Author

**Nikita Jadhav**

Machine Learning and Deep Learning Projects

## 🔗 GitHub Repository

[ Cats vs Dogs Image Classification](https://github.com/nikitajadhav-01/Cats-vs-Dogs-Image-Classification)
