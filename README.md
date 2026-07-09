# 🎙️ Jarvis — Python Desktop Voice Assistant

A desktop voice assistant built in Python that listens for a wake word ("Jarvis"), understands spoken commands, and responds with natural voice output. Inspired by Iron Man's AI, built for real-world desktop productivity.


[![Demo Video](https://img.shields.io/badge/Demo-YouTube-red)](Currently Video Not Available)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)


## ✨ Features

- 🎤 **Wake word detection** — activates on "Jarvis"
- 🗣️ **Text-to-speech responses** using `pyttsx3`
- 🌐 **Web navigation** — open websites by voice command
- 📰 **Live news headlines** via NewsAPI
- 🎵 **Music playback** from a local library
- 🖥️ **System control** — volume, mute, screenshots, launch apps (calculator, file explorer)
- ⏰ **Time & date** queries

## 🛠️ Tech Stack

| Component            | Library              |
|-----------------------|----------------------|
| Speech recognition     | `speech_recognition` |
| Text-to-speech         | `pyttsx3`             |
| News                   | NewsAPI (`requests`)  |
| System automation      | `pyautogui`, `subprocess` |
| Config management      | `python-dotenv`       |

## 📁 Project Structure

```
jarvis/
├── data/
│   ├── musicLibrary.py      # Song name → URL mapping
│   └── websites.py          # Website name → URL mapping
├── main.py                  # Entry point — wake word loop & command router
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## 🚀 Getting Started

### Prerequisites
- Python 3.9+
- A working microphone and speakers
- A free [NewsAPI](https://newsapi.org/register) key

### Installation

1. **Clone the repo**
   ```bash
   git clone https://github.com/Dipansu088/Jarvis-Voice-Assistant.git
   cd Jarvis-Voice-Assistant
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
   > **Note (Windows):** if `PyAudio` fails to install via pip, download the matching wheel from [here](https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio) or install via `pipwin install pyaudio`.

4. **Set up environment variables**
   ```bash
   cp .env.example .env
   ```
   Then open `.env` and add your NewsAPI key.

5. **Run Jarvis**
   ```bash
   python main.py
   ```

### Usage

Say **"Jarvis"** to wake the assistant, then speak a command such as:
- *"What's the time?"*
- *"Open YouTube"*
- *"Play [song name]"*
- *"Get news"*
- *"Take a screenshot"*
- *"Volume up"*

## 🎬 Demo

📺 [Watch the full demo on YouTube](Currently Video Not Available)

> This project relies on local hardware (microphone/speakers/OS-level control), so it can't be run in a cloud sandbox like GitHub Codespaces — the video above is the best way to see it in action.

## 🗺️ Roadmap

- [ ] LLM integration for natural conversation and open-ended Q&A
- [ ] Desktop GUI (CustomTkinter) with live status display
- [ ] Background-threaded listening loop
- [ ] Animated voice waveform visualizer

## 👤 Author

**Dipansu Pattanayak**
BCA 2026 Graduate, Centurion University
- GitHub: [Dipansu088](https://github.com/Dipansu088)
- LinkedIn: [Dipansu Pattanayak](https://www.linkedin.com/in/dipansu-pattanayak/)

## 📄 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.
