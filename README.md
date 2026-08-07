<div align="center">

# 🖐️ AI Sign Language Translator

### Real-Time Sign Language → Text → Speech

An AI-powered computer vision application that recognizes sign language gestures through a webcam and converts them into letters, words, sentences, and speech.

![Python](https://img.shields.io/badge/Python-3.11-blue?style=for-the-badge&logo=python)
![TensorFlow](https://img.shields.io/badge/TensorFlow-Keras-orange?style=for-the-badge&logo=tensorflow)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-red?style=for-the-badge&logo=opencv)
![MediaPipe](https://img.shields.io/badge/MediaPipe-Hand%20Tracking-green?style=for-the-badge)
![CustomTkinter](https://img.shields.io/badge/GUI-CustomTkinter-purple?style=for-the-badge)

[✨ Features](#-features) •
[⚙️ Tech Stack](#️-tech-stack) •
[📂 Structure](#-project-structure) •
[🚀 Installation](#-installation) •
[🎯 Usage](#-usage) •
[🔮 Future](#-future-improvements)

</div>

---

## 📌 Project Status

🟢 **Working Prototype**

Real-time sign recognition, word/sentence formation, desktop GUI, and Text-to-Speech functionality are implemented.

---

## ✨ Features

- 🎥 Real-time webcam sign detection
- 🖐️ 21-point hand landmark extraction
- 🤖 TensorFlow/Keras based sign prediction
- 🔤 Letter and word formation
- 📝 Sentence generation
- 🗣️ Text-to-Speech output
- 🖥️ Interactive desktop GUI
- 📊 Confidence and FPS display
- 💾 Save conversation/output

---

## ⚙️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming |
| OpenCV | Webcam & image processing |
| MediaPipe | Hand landmark detection |
| TensorFlow/Keras | Machine Learning model |
| NumPy | Numerical processing |
| Scikit-learn | Data preprocessing |
| CustomTkinter | Desktop GUI |
| Text-to-Speech | Voice output |

---

## 🔄 Main Pipeline

```text
Webcam
   ↓
OpenCV
   ↓
MediaPipe Hand Detection
   ↓
21 Hand Landmarks
   ↓
Preprocessing
   ↓
TensorFlow/Keras Model
   ↓
Sign Prediction
   ↓
Word Builder
   ↓
Sentence
   ↓
Text-to-Speech 🔊

## 📂 Project Structure

```text
AI-Sign-Language-Translator/
├── dataset/
├── models/
├── src/
├── output/
├── app.py
├── requirements.txt
├── .gitignore
└── README.md

## 🚀 Installation

```bash
git clone https://github.com/11muskan11/AI-Sign-Language-Translator.git
cd AI-Sign-Language-Translator

python -m venv venv
venv\Scripts\activate

pip install -r requirements.txt

## 🚀 Usage

1. Start the application.
2. Allow webcam access.
3. Show a supported sign to the camera.
4. The model predicts the sign.
5. Build words and sentences.
6. Use `Space` and `Delete` when required.
7. Click **Speak Sentence 🔊** for speech output.
8. Save the generated output if required.

## 🔮 Future Improvements

- Dynamic gesture recognition
- Complete word recognition
- Multi-hand recognition
- Support for multiple sign languages
- Web and mobile deployment

## 👩‍💻 Author

**Muskan Pal**

Computer Science Engineering Student

AI • Machine Learning • Data Science • Computer Vision

## ⭐ Support

If you like this project, consider giving the repository a ⭐ on GitHub!

🤟 **Turning Hand Gestures Into Communication**