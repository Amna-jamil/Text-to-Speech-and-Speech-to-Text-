#  Text-to-Speech and Speech-to-Text Application

![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Status](https://img.shields.io/badge/Status-Active-brightgreen.svg)

A comprehensive Python application that converts text to speech and speech to text with advanced NLP sentiment analysis and keyword extraction capabilities. Features a user-friendly GUI built with Tkinter.

##  Table of Contents

- [Features](#-features)
- [Requirements](#-requirements)
- [Installation](#-installation)
- [Quick Start](#-quick-start)
- [Usage](#-usage)
- [Project Structure](#-project-structure)
- [API Reference](#-api-reference)
- [Requirements Details](#-requirements-details)
- [Troubleshooting](#-troubleshooting)
- [Contributing](#-contributing)
- [License](#-license)

##  Features

- ** Speech-to-Text**: Convert audio input from your microphone into text using Google's speech recognition API
- ** Text-to-Speech**: Dual TTS support
  - Online conversion using Google Text-to-Speech (gTTS)
  - Offline conversion using pyttsx3
- ** NLP Analysis**: 
  - Sentiment analysis with polarity scores
  - Automatic keyword extraction
  - Stopword filtering
- **⏯ Recording Controls**: Start, pause, resume, and stop recording sessions
- ** User-Friendly GUI**: Intuitive interface built with Tkinter
- ** Multi-threaded**: Responsive UI with background processing

##  Requirements

- **Python**: 3.7 or higher
- **Operating System**: Windows, macOS, or Linux
- **Microphone**: Required for speech-to-text functionality
- **Internet Connection**: Required for Google Speech Recognition and gTTS

##  Installation

### Option 1: Clone the Repository

```bash
git clone https://github.com/yourusername/text-speech-app.git
cd text-speech-app
```

### Option 2: Download as ZIP

Download the repository and extract it to your desired location.

### Step 1: Install Python

Ensure you have Python 3.7+ installed. Download from [python.org](https://www.python.org/)

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

Or install manually:

```bash
pip install SpeechRecognition gtts pyttsx3 nltk
```

**Note**: Tkinter usually comes pre-installed with Python. If not, install it:
- **Ubuntu/Debian**: `sudo apt-get install python3-tk`
- **Fedora**: `sudo dnf install python3-tkinter`
- **macOS**: Already included with Python

##  Quick Start

1. **Clone the repository or download the files**
2. **Install dependencies** (see Installation section)
3. **Run the application**:
   ```bash
   python main.py
   ```

##  Usage

### Running the Application

```bash
python main.py
```

The GUI window will open with an intuitive interface for text and speech operations.

### Available Controls

| Function | Description |
|----------|-------------|
| ** Start Recording** | Begin speech-to-text capture from microphone |
| **⏸️ Pause Recording** | Pause the current recording session |
| **▶️ Resume Recording** | Continue recording after pausing |
| **⏹️ Stop Recording** | End the recording session |
| **🔊 Text-to-Speech (Online)** | Convert text input to speech using Google TTS |
| ** Text-to-Speech (Offline)** | Convert text input to speech using pyttsx3 |
| ** NLP Analysis** | Analyze sentiment and extract keywords from text |

### Example Workflow

1. Click "Start Recording" to begin capturing speech
2. Speak naturally into your microphone
3. Application converts speech to text and displays it
4. NLP analysis automatically shows sentiment and keywords
5. Use "Stop Recording" to end the session

##  Project Structure

```
text-to-speech-and-speech-to-text/
├── main.py                 # Main application file
├── README.md              # This file
├── requirements.txt       # Python dependencies
└── tts_output.mp3        # Generated audio file (created at runtime)
```

##  API Reference

### Core Functions

#### `analyze_text(text)`
Performs NLP analysis on the given text.

**Parameters:**
- `text` (str): Text to analyze

**Returns:**
- Sentiment scores (positive, negative, neutral, compound)
- List of extracted keywords (stopwords filtered)

#### `speech_to_text()`
Captures audio from microphone and converts to text.

**Features:**
- Continuous listening with timeout handling
- Real-time text display
- Automatic NLP analysis
- Error handling for audio clarity issues

#### `text_to_speech()`
Converts input box text to speech using Google TTS.

**Features:**
- Online conversion
- Saves as MP3 file
- Auto-plays audio

#### `offline_tts()`
Converts input box text to speech using pyttsx3.

**Features:**
- Works without internet
- Immediate playback
- No file storage

#### Recording Control Functions
- `pause_recording()`: Pause active recording
- `resume_recording()`: Resume paused recording
- `stop_recording()`: Stop and end recording session

##  Requirements Details

| Package | Version | Purpose |
|---------|---------|---------|
| tkinter | (built-in) | GUI Framework |
| speech_recognition | Latest | Speech-to-text conversion |
| gtts | Latest | Google Text-to-Speech |
| pyttsx3 | Latest | Offline text-to-speech |
| nltk | Latest | NLP processing |

##  Troubleshooting

### Issue: "Could not understand audio"

**Solution:**
- Speak clearly and directly into the microphone
- Reduce background noise
- Check microphone levels in system settings
- Ensure microphone is not muted

### Issue: Speech recognition not working

**Solution:**
- Verify internet connection (required for Google API)
- Check if microphone is properly connected
- Update speech_recognition: `pip install --upgrade SpeechRecognition`

### Issue: Text-to-speech not playing

**Solution:**
- Ensure speakers/headphones are connected
- Check system volume settings
- Verify that audio drivers are up-to-date
- Try offline TTS instead of online

### Issue: NLTK data not found

**Solution:**
- The application automatically downloads required NLTK data on first run
- If issues persist, manually run:
  ```python
  import nltk
  nltk.download('vader_lexicon')
  nltk.download('punkt')
  nltk.download('stopwords')
  ```

### Issue: Tkinter not found

**Solution:**
- **Windows**: Tkinter is included with Python installer
- **Ubuntu/Debian**: `sudo apt-get install python3-tk`
- **Fedora**: `sudo dnf install python3-tkinter`
- **macOS**: Install Python from [python.org](https://www.python.org/) (includes Tkinter)

##  Contributing

Contributions are welcome! Here's how to contribute:

1. **Fork** the repository
2. **Create** a feature branch (`git checkout -b feature/AmazingFeature`)
3. **Commit** your changes (`git commit -m 'Add some AmazingFeature'`)
4. **Push** to the branch (`git push origin feature/AmazingFeature`)
5. **Open** a Pull Request

### Development Guidelines

- Follow PEP 8 style guide
- Add comments for complex logic
- Test thoroughly before submitting PR
- Update documentation as needed

##  License

This project is licensed under the MIT License - see the LICENSE file for details.

You are free to use, modify, and distribute this software for personal or commercial purposes.


##  Support

If you encounter any issues or have questions:
1. Check the [Troubleshooting](#-troubleshooting) section
2. Review existing issues in the repository
3. Create a new issue with detailed description

##  Changelog

### Version 1.0.0
- Initial release
- Speech-to-text conversion
- Text-to-speech (online and offline)
- NLP sentiment analysis and keyword extraction
- Recording controls (pause, resume, stop)
- User-friendly GUI

---

