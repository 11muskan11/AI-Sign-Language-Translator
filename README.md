# 🖐️ AI Sign Language Translator

> A real-time AI-powered Sign Language Translator that recognizes hand signs through a webcam and converts them into text and speech.

<p align="center">

<img src="https://img.shields.io/badge/Python-3.11-blue?style=for-the-badge&logo=python" />
<img src="https://img.shields.io/badge/TensorFlow-Keras-orange?style=for-the-badge&logo=tensorflow" />
<img src="https://img.shields.io/badge/OpenCV-Computer%20Vision-red?style=for-the-badge&logo=opencv" />
<img src="https://img.shields.io/badge/MediaPipe-Hand%20Tracking-green?style=for-the-badge" />
<img src="https://img.shields.io/badge/GUI-CustomTkinter-purple?style=for-the-badge" />

</p>

---

## 📌 Overview

**AI Sign Language Translator** is a real-time computer vision and machine learning application designed to recognize hand signs using a webcam.

The system detects the user's hand, extracts **21 hand landmarks**, processes the landmark coordinates using a trained machine learning model, and predicts the corresponding sign.

The predicted signs are then converted into:

**Hand Sign → Letter → Word → Sentence → Speech**

The application provides a desktop GUI where users can see the camera feed, prediction, confidence score, current word, sentence, and other controls.

---

## ✨ Features

- 🖐️ Real-time hand detection
- 📍 Extraction of 21 hand landmarks
- 🤖 Deep learning based sign classification
- 🎯 Prediction confidence score
- 🔤 Real-time letter recognition
- 📝 Automatic word building
- 💬 Sentence formation
- ␣ Space functionality
- 🗑️ Delete functionality
- 🔊 Text-to-Speech conversion
- 💻 Modern desktop GUI
- 📷 Live webcam integration
- 💾 Save generated sentences
- 📊 Prediction history
- ⚡ Real-time prediction pipeline

---

## 🧠 How It Works

The complete pipeline works as follows:

```text
             Webcam
                │
                ▼
        ┌─────────────────┐
        │   OpenCV Camera │
        └────────┬────────┘
                 │
                 ▼
        ┌─────────────────┐
        │ MediaPipe Hands │
        └────────┬────────┘
                 │
                 ▼
        ┌─────────────────────┐
        │ 21 Hand Landmarks   │
        │ (x, y, z coordinates)│
        └────────┬────────────┘
                 │
                 ▼
        ┌─────────────────┐
        │ Preprocessing   │
        └────────┬────────┘
                 │
                 ▼
        ┌─────────────────┐
        │ TensorFlow/Keras│
        │ Classification  │
        └────────┬────────┘
                 │
                 ▼
        ┌─────────────────┐
        │ Sign Prediction │
        └────────┬────────┘
                 │
                 ▼
        ┌─────────────────────┐
        │ Word Builder        │
        │ Sentence Builder    │
        └────────┬────────────┘
                 │
          ┌──────┴───────┐
          ▼              ▼
       Text Output     TTS Output
