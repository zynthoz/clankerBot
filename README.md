<!-- # 🎤 Premium AI Assistant

A lightweight, fully-local voice assistant with premium-quality speech using Whisper (STT), Kokoro (TTS), and Llama 3.2 (LLM).

## ✨ Features

- 🎙️ **High-quality Speech Recognition** - Whisper tiny/base models
- 🔊 **Premium Text-to-Speech** - Kokoro TTS with natural-sounding voices
- 🤖 **Smart LLM Responses** - Llama 3.2 for intelligent conversations
- 🔒 **100% Local** - No cloud dependencies, complete privacy
- ⚡ **Lightweight** - Runs on CPU, ~1.75GB total size
- 🆓 **Free & Open Source** - All components are FOSS

## 📋 Requirements

### Software
- **Python 3.8+**
- **Ollama** - Download from [ollama.ai](https://ollama.ai)
- **Windows/macOS/Linux** - Cross-platform compatible

### Hardware
- **CPU**: 4-core or better (Intel i5/Ryzen 5+)
- **RAM**: 6GB minimum, 8GB recommended
- **Storage**: 3GB for models
- **Microphone & Speakers** - For voice interaction

## 🚀 Quick Start

### 1. Install Ollama
Download and install from [ollama.ai](https://ollama.ai)

### 2. Clone/Download this project
```bash
cd path/to/your/project
```

### 3. Run Setup Script (Windows)
```powershell
.\setup.ps1
```

Or manually:
```bash
# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (macOS/Linux)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Pull LLM model
ollama pull llama3.2:1b
```

### 4. Run the Assistant
```bash
python assistant.py
```

Or try the demo:
```bash
python demo.py
```

## 🎯 Usage

### Interactive Mode
```bash
python assistant.py
```

Commands:
- Press **ENTER** to start 5-second voice recording
- Type **'quit'** to exit
- Type **'voice'** to change voice
- Type **'clear'** to clear conversation history

### Programmatic Usage
```python
from assistant import PremiumAssistant

# Initialize
assistant = PremiumAssistant(
    stt_model="tiny.en",
    tts_voice="af_sarah",
    llm_model="llama3.2:1b"
)

# Process voice input
user_text, response_text, audio_file = assistant.process(
    duration=5,  # Record for 5 seconds
    play_response=True
)

# Or use individual components
text = assistant.listen()  # Record and transcribe
response = assistant.think(text)  # Get LLM response
assistant.speak(response)  # Speak response
```

## 🎭 Available Voices

### American Voices
- **`af`** - American Female (neutral)
- **`af_bella`** - Bella (expressive, warm)
- **`af_sarah`** - Sarah (professional, clear) ⭐ Default
- **`am_adam`** - Adam (friendly male)
- **`am_michael`** - Michael (professional male)

### British Voices
- **`bf_emma`** - Emma (British Female)
- **`bf_isabella`** - Isabella (British Female, elegant)
- **`bm_george`** - George (British Male)
- **`bm_lewis`** - Lewis (British Male)

Change voice in code:
```python
assistant.change_voice("am_adam")  # Switch to male voice
```

## ⚙️ Configuration

Edit `config.json` to customize:
- Default voice
- STT model size
- LLM model
- Recording duration
- System prompt (assistant personality)

```json
{
  "assistant_name": "Alex",
  "default_voice": "af_sarah",
  "stt_model": "tiny.en",
  "llm_model": "llama3.2:1b",
  "recording_duration": 5
}
```

## 🔧 Advanced Options

### Use Better Models (Higher Quality)

**STT**: Upgrade Whisper model
```python
assistant = PremiumAssistant(stt_model="base.en")  # Better accuracy
# or stt_model="small.en" for even better (but slower)
```

**LLM**: Use larger model
```bash
ollama pull llama3.2:3b  # Better responses, needs more RAM
```
```python
assistant = PremiumAssistant(llm_model="llama3.2:3b")
```

### Record from Audio File
```python
user_text = assistant.listen(audio_file="recording.wav")
```

### Adjust Recording Duration
```python
user_text = assistant.listen(duration=10)  # 10 seconds
```

### Custom System Prompt
```python
system_prompt = "You are a pirate AI assistant. Speak like a pirate!"
response = assistant.think(user_text, system_prompt=system_prompt)
```

## 📁 Project Structure

```
premium-ai-assistant/
├── assistant.py           # Main assistant class
├── demo.py               # Simple demo script
├── requirements.txt      # Python dependencies
├── setup.ps1            # Windows setup script
├── config.json          # Configuration file
├── README.md            # This file
└── venv/                # Virtual environment (created during setup)
```

## 🐛 Troubleshooting

### "Ollama not found"
- Install Ollama from [ollama.ai](https://ollama.ai)
- Make sure Ollama is running (it runs as a background service)

### "No module named 'kokoro_onnx'"
```bash
pip install kokoro-onnx
```

### "Audio device not found"
- Make sure you have a working microphone
- Check your system audio settings
- Try installing PyAudio: `pip install pyaudio`

### Slow performance
- Use smaller models: `tiny.en` for STT, `llama3.2:1b` for LLM
- Close other applications to free up RAM
- Consider using `base.en` instead of `small.en` for Whisper

### Kokoro voice not downloading
The voice models download automatically on first use. If issues occur:
```bash
# Reinstall Kokoro
pip uninstall kokoro-onnx
pip install kokoro-onnx
```

## 📊 Performance Metrics

| Component | Model | Size | RAM Usage | Speed |
|-----------|-------|------|-----------|-------|
| STT | Whisper tiny.en | 75MB | ~500MB | Real-time |
| TTS | Kokoro-82M | 330MB | ~500MB | Real-time |
| LLM | Llama 3.2 1B | 1.3GB | ~2GB | <1s response |
| **Total** | - | **1.75GB** | **~3-4GB** | **<2s end-to-end** |

## 🔐 Privacy

✅ **Everything runs locally** - No data sent to cloud
✅ **No internet required** (after initial setup)
✅ **No telemetry or tracking**
✅ **Your conversations stay on your machine**

## 📝 License

This project uses the following open-source components:
- **Whisper** - MIT License
- **Kokoro TTS** - MIT License
- **Llama 3.2** - Llama 3.2 Community License
- **Ollama** - MIT License

## 🤝 Contributing

Contributions welcome! Feel free to:
- Report bugs
- Suggest features
- Submit pull requests
- Share your voice assistant projects

## 🙏 Acknowledgments

- OpenAI for Whisper
- Meta for Llama 3.2
- Kokoro TTS team for premium voices
- Ollama team for easy LLM deployment

## 📞 Support

For issues or questions:
1. Check the Troubleshooting section
2. Review component documentation:
   - [Whisper](https://github.com/openai/whisper)
   - [Kokoro](https://github.com/thewh1teagle/kokoro-onnx)
   - [Ollama](https://ollama.ai)

---

Made with ❤️ using 100% free and open-source software -->
