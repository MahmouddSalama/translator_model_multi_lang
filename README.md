# 🌐 Multi-Language Translator with AI

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://streamlit.io/)

A professional, real-time multi-language translation application built with Streamlit, Google Translator API, and speech recognition. This project also includes a deep learning research component featuring a custom-trained Transformer model for English-to-Arabic translation.

---

## 📑 Table of Contents
- [✨ Features](#-features)
- [🛠 Tech Stack](#-tech-stack)
- [🏗 Project Structure](#-project-structure)
- [🚀 Installation](#-installation)
- [💻 Usage](#-usage)
- [🧠 AI & Deep Learning](#-ai--deep-learning)
- [📸 Screenshots & Demos](#-screenshots--demos)
- [🤝 Contributing](#-contributing)
- [📄 License](#-license)
- [🙏 Acknowledgements](#-acknowledgements)

---

## ✨ Features
*   **Text Translation:** Supports multiple languages (English, Arabic, Spanish, French, German, Chinese).
*   **Voice-to-Text Translation:** Real-time speech recognition for hands-free translation.
*   **Audio Output:** Text-to-speech functionality to hear translations in the target language.
*   **User Management:** Secure login and registration system with SQLite database.
*   **Deep Learning Model:** Research notebook with a custom Transformer model trained on English-Arabic datasets.

---

## 🛠 Tech Stack
| Category | Tools/Libraries |
| :--- | :--- |
| **Frontend** | Streamlit |
| **Translation Engine** | `deep-translator` (Google API) |
| **Speech & Audio** | `SpeechRecognition`, `gTTS`, `pygame`, `pydub` |
| **Database** | SQLite3 |
| **Machine Learning** | `PyTorch`, `torchtext`, `Spacy`, `Pandas`, `NumPy` |

---

## 🏗 Project Structure
```text
translator_model_multi_lang/
├── application/             # Core application logic
│   ├── answers/             # Temporary audio files
│   ├── database.py         # SQLite database management
│   ├── gui.py              # Main translation interface
│   ├── login_register_app.py # Authentication system
│   ├── model.py            # Translation & Audio logic
│   └── run.py               # Launcher script
├── data/                    # Dataset & Database files
├── screens/                 # UI Screenshots & Assets
├── videos/                  # Project demonstration videos
├── english_arabic_translator.ipynb # Deep Learning research
└── requirements.txt         # Project dependencies
```

---

## 🚀 Installation

### 1. Clone the repository
```bash
git clone https://github.com/MahmouddSalama/translator_model_multi_lang.git
cd translator_model_multi_lang
```

### 2. Set up a virtual environment (Optional but Recommended)
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

> [!NOTE]
> Ensure you have `ffmpeg` installed on your system for audio processing (required by `pydub`).

---

## 💻 Usage

To launch the application, run the following command:

```bash
python application/run.py
```

1.  **Register/Login:** Create an account or use an existing one to access the translator.
2.  **Input Text:** Choose your source and target languages and type the text.
3.  **Real-Time Translation:** Click "Start Real-Time Translation" to use your microphone.
4.  **Audio:** The app will automatically play the translation audio after processing.

---

## 🧠 AI & Deep Learning
The `english_arabic_translator.ipynb` notebook contains a complete pipeline for training a **Transformer-based NMT (Neural Machine Translation)** model.

*   **Dataset:** Ara-Eng translation pairs (24,638 rows).
*   **Architecture:** Multi-head attention Transformer (3 layers, 8 heads).
*   **Preprocessing:** Tokenization via `Spacy` (English & Arabic).
*   **Metrics:** BLEU score evaluation.

---

## 📸 Screenshots & Demos

### User Interface
![GUI Screenshot](https://raw.githubusercontent.com/MahmouddSalama/translator_model_multi_lang/main/screens/gui/SNAG-24111315255100.png)

### Video Demo
You can find demo videos in the [videos/](videos/) directory showing the app in action.

---

## 🤝 Contributing
Contributions are welcome! If you'd like to improve the model or the application, please:
1. Fork the project.
2. Create shared feature branch (`git checkout -b feature/AmazingFeature`).
3. Commit changes (`git commit -m 'Add AmazingFeature'`).
4. Push to branch (`git push origin feature/AmazingFeature`).
5. Open a Pull Request.

---

## 📄 License
Distributed under the MIT License. See `LICENSE` for more information.

---

## 🙏 Acknowledgements
*   [Google Translator API](https://translate.google.com/)
*   [Streamlit Documentation](https://docs.streamlit.io/)
*   [PyTorch Transformer Tutorial](https://pytorch.org/tutorials/beginner/translation_transformer.html)
*   GitHub User: [MahmouddSalama](https://github.com/MahmouddSalama)

---
<p align="center">Made with ❤️ for Open Source</p>
