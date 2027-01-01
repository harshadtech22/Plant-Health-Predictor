# 🌿 Plant Health Predictor

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![TensorFlow](https://img.shields.io/badge/TensorFlow-Keras-FF6F00?logo=tensorflow&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-Web%20App-000000?logo=flask&logoColor=white)
![Tkinter](https://img.shields.io/badge/Tkinter-Desktop%20GUI-green)

A deep learning-based plant disease detection system that classifies leaf images as **Healthy** or **Diseased** using a trained TensorFlow/Keras model (`new_plant_model.keras`). It comes with both a **Flask Web Application** and a **Tkinter Desktop GUI**.

---

## ✨ Features

- **Web Interface (Flask):** Upload leaf images in your browser for instant predictions with color-coded results.
- **Desktop GUI (Tkinter):** Standalone local app featuring image previews, color-coded status, and confidence scores.
- **Deep Learning Powered:** Built with a custom TensorFlow/Keras image classification model (`224x224` input).
- **Cloud Ready:** Easily runnable on Google Colab using `pyngrok`.

---

## 📂 Dataset & Model

Due to GitHub file size limits, the dataset (and large model files, if applicable) are hosted on Google Drive:

- **Dataset:** [Download Dataset from Google Drive]([YOUR_GOOGLE_DRIVE_LINK_HERE](https://drive.google.com/drive/folders/1M2M7UkXNoYtXksolV0uX6ZyC_mCbJukP?usp=drive_link))
- **Model File:** Place `new_plant_model.keras` in the project root directory (or update `MODEL_PATH` in the scripts).

---

## 🛠️ Prerequisites

- **Python 3.10 or higher** (required for `match-case` syntax in the Tkinter GUI)
- `pip` package manager

---

## 💻 Run Locally

### 1. Clone the Repository
```bash
git clone [https://github.com/harshadtech22/Plant-Health-Predictor.git](https://github.com/harshadtech22/Plant-Health-Predictor.git)
cd Plant-Health-Predictor
