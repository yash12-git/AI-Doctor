# AI Doctor with Vision and Voice

An AI-powered medical assistant that uses computer vision to analyze medical images and voice synthesis to provide a diagnosis.

## Features
- **Speech-to-Text:** Transcribes patient voice using Groq (Whisper).
- **Vision Analysis:** Analyzes medical images using Llama-3 (Vision).
- **Voice Response:** Generates professional doctor responses via ElevenLabs or gTTS.
- **Interactive UI:** Built with Gradio for a seamless user experience.

## Setup
1. Clone the repository.
2. Install dependencies: `pip install -r requirements.txt`
3. Add your API keys to a `.env` file.
4. Run the app: `python gradio_app.py`