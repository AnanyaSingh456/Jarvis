# Jarvis AI Assistant

A sophisticated voice-activated AI assistant that combines conversational AI, automation, real-time web search, and image generation capabilities in a single integrated application.

## 🌟 Features

- **Voice Interaction**: Natural speech-to-text and text-to-speech capabilities
- **Intelligent Decision Making**: AI-powered query classification and routing
- **Real-time Web Search**: Access to up-to-date information from the internet
- **Automation**: Control applications and system operations through voice commands
- **Image Generation**: Create images based on text descriptions
- **Multi-language Support**: Configurable input language and voice output
- **Graphical Interface**: User-friendly PyQt5-based GUI
- **Chat History**: Persistent conversation logging

## 🏗️ Architecture

The project is structured into three main components:

```
Jarvis AI/
├── Main.py              # Application entry point and orchestration
├── Backend/             # Core AI and processing modules
│   ├── Model.py         # Decision-making and query classification
│   ├── SpeechToText.py  # Voice recognition
│   ├── TextToSpeech.py  # Voice synthesis
│   ├── Chatbot.py       # Conversational AI
│   ├── RealtimeSearchEngine.py  # Web search integration
│   ├── Automation.py    # System automation
│   └── ImageGeneration.py  # AI image generation
├── Frontend/            # User interface components
│   ├── GUI.py          # Main graphical interface
│   ├── Graphics/       # UI assets and resources
│   └── Files/          # Temporary data storage
└── Data/               # Persistent data storage
```

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- Windows OS (optimized for Windows environment)
- Microphone for voice input
- Internet connection for real-time features

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd "Jarvis AI"
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r Requirements.txt
   ```

4. **Configure environment variables**
   
   Create a `.env` file in the root directory with the following variables:
   ```env
   CohereAPIKey = your_cohere_api_key
   GroqAPIKey = your_groq_api_key
   SERPAPI_KEY = your_serpapi_key
   HuggingFaceAPIKey = your_huggingface_api_key
   Username = Your Name
   Assistantname = Jarvis
   InputLanguage = en
   AssistantVoice = en-CA-LiamNeural
   ```

5. **Run the application**
   ```bash
   python Main.py
   ```

## 🔧 Configuration

### API Keys Required

The application requires API keys from the following services:

- **Cohere**: For conversational AI capabilities
- **Groq**: For fast AI inference
- **SERPAPI**: For web search functionality
- **Hugging Face**: For image generation models

### Voice Settings

- `InputLanguage`: Language for speech recognition (default: `en`)
- `AssistantVoice`: Voice output configuration (default: `en-CA-LiamNeural`)

## 📝 Usage

### Voice Commands

Jarvis responds to various types of commands:

- **General Questions**: "What's the weather like today?"
- **Real-time Search**: "What are the latest news headlines?"
- **Automation**: "Open notepad", "Play music", "Close browser"
- **Image Generation**: "Generate a sunset over mountains", "Create 3 images of cats"
- **System Control**: "System shutdown", "Show system info"

### GUI Controls

The graphical interface provides:
- **Microphone Toggle**: Enable/disable voice input
- **Status Indicators**: Current assistant state (Listening, Thinking, Answering)
- **Chat Display**: Conversation history
- **Text Input**: Alternative to voice input

### Supported Functions

The assistant can handle the following automation functions:
- `open` - Launch applications
- `close` - Close applications
- `play` - Play media content
- `system` - System operations
- `content` - Content generation
- `google search` - Web search queries
- `youtube search` - YouTube video search

## 🔌 Dependencies

### Core Libraries
- **python-dotenv**: Environment variable management
- **PyQt5**: Graphical user interface
- **pygame**: Audio processing
- **edge-tts**: Text-to-speech synthesis

### AI & ML
- **groq**: Fast AI inference
- **cohere**: Conversational AI
- **tavily-python**: Real-time search
- **pillow**: Image processing

### Web & Automation
- **selenium**: Web browser automation
- **webdriver-manager**: Browser driver management
- **pywhatkit**: WhatsApp automation
- **AppOpener**: Application control

### Utilities
- **requests**: HTTP client
- **bs4**: Web scraping
- **rich**: Rich text formatting
- **keyboard**: Keyboard control
- **mtranslate**: Translation services

## 🛠️ Development

### Project Structure

- **Main.py**: Entry point, threading management, and main execution loop
- **Backend/**: Core processing modules
- **Frontend/**: User interface components
- **Data/**: Persistent storage for chat logs and configuration

### Key Components

1. **Decision Making Model** (`Backend/Model.py`):
   - Classifies user queries
   - Routes to appropriate processing modules
   - Handles multi-query scenarios

2. **Speech Processing** (`Backend/SpeechToText.py`, `Backend/TextToSpeech.py`):
   - Converts speech to text using recognition APIs
   - Synthesizes text to speech with natural voices

3. **Real-time Search** (`Backend/RealtimeSearchEngine.py`):
   - Integrates with web search APIs
   - Provides current information from the internet

4. **Automation Engine** (`Backend/Automation.py`):
   - Controls system applications
   - Executes user commands

5. **Image Generation** (`Backend/ImageGeneration.py`):
   - Creates images from text descriptions
   - Supports multiple image generation requests

## 🙏 Acknowledgments

- **Cohere** - For providing powerful conversational AI capabilities
- **Groq** - For fast AI inference services
- **Hugging Face** - For machine learning models and APIs
- **SERPAPI** - For reliable web search functionality

**Note**: This application requires active internet connections for real-time features and API-based services. Ensure all API keys are properly configured before running the application.

### Made with ❤️ by Ananya Singh