# 🩺 Pneumonia Detection using Chest X-Ray Images

A Deep Learning based web application that detects **Pneumonia** from Chest X-Ray images using a trained TensorFlow/Keras model. The application provides real-time predictions through an interactive Streamlit interface.

## 🚀 Live Demo

🔗 https://pneumonia-classifier-soumya.streamlit.app/

---

## 📌 Features

- Upload Chest X-Ray images (.jpg/.jpeg/.png)
- Automatic image preprocessing
- Deep Learning based prediction
- Detects:
  - ✅ NORMAL
  - ✅ PNEUMONIA
- Confidence score for every prediction
- Clean and interactive Streamlit UI
- Deployed on Streamlit Community Cloud

---

## 🛠 Tech Stack

- Python
- TensorFlow / Keras
- Streamlit
- NumPy
- Pandas
- Pillow

---

## 📂 Project Structure

```
Pneumonia-Classifier/
│
├── app.py
├── custom_pre_trained_model_10.h5
├── requirements.txt
├── runtime.txt
├── .streamlit/
│   └── config.toml
└── README.md
```

---

## ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/Soumyaranjan-Das846/Pneumonia-Classifier.git
```

Move into the project

```bash
cd Pneumonia-Classifier
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
streamlit run app.py
```

---

## 📸 Demo

### Normal Prediction

![Normal Prediction](images/normal_prediction.png)

### Pneumonia Prediction

![Pneumonia Prediction](images/pneumonia_prediction.png)

---

## 📊 Model Output

The model predicts

- NORMAL
- PNEUMONIA

along with prediction confidence.

Example

```
NORMAL — 91.24%
```

or

```
PNEUMONIA — 99.98%
```

---

## 💡 Future Improvements

- Multi-class lung disease classification
- Grad-CAM visualization
- Mobile-friendly UI
- Explainable AI (XAI)
- Faster inference

---

## 👨‍💻 Author

**Soumyaranjan Das**

GitHub:
https://github.com/Soumyaranjan-Das846
