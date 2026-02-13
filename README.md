# 👋 SignSpeak: Real-time ASL Interpreter

SignSpeak is an AI-powered application that bridges the communication gap for the deaf and hard of hearing community. It uses computer vision to translate American Sign Language (ASL) gestures into text and speech in real-time.

![SignSpeak Demo](https://placehold.co/600x400?text=SignSpeak+Demo+Placeholder) 
*(Replace with actual screenshot)*

## 🌟 Key Features

*   **Real-time Recognition**: Instantly detects hand gestures using MediaPipe Hands.
*   **ASL to Text**: Translates static ASL alphabets (A, B, C, D, L, V, Y) into text.
*   **Text-to-Speech**: Converts recognized sentences into audible speech for seamless communication.
*   **Accessible UI**: High-contrast, easy-to-read interface designed for accessibility.
*   **Privacy First**: All processing happens locally on your device; no video is uploaded to the cloud.

## 🛠️ Tech Stack

*   **Language**: Python
*   **Framework**: Streamlit
*   **Computer Vision**: MediaPipe, OpenCV
*   **Text-to-Speech**: pyttsx3

## 🚀 Getting Started

### Prerequisites

*   Python 3.8+
*   Webcam

### Installation

1.  **Clone the repository** (or download the source code):
    ```bash
    git clone https://github.com/yourusername/SignSpeak.git
    cd SignSpeak
    ```

2.  **Create a virtual environment** (recommended):
    ```bash
    python -m venv venv
    
    # Windows
    venv\Scripts\activate
    
    # macOS/Linux
    source venv/bin/activate
    ```

3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

### Usage

1.  Run the application:
    ```bash
    streamlit run app.py
    ```
2.  Allow access to your webcam when prompted.
3.  Hold up your hand to the camera and make ASL signs!
4.  Detected characters will appear on screen.
5.  Use the "Speak Sentence" button to hear the translation.

## 🤝 Contribution

Contributions are welcome! If you'd like to improve the classifier or add more signs, feel free to fork the repository and submit a pull request.

## 📄 License

This project is licensed under the MIT License.
