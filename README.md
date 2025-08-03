# Text-to-Speech Converter

A web-based Text-to-Speech application using Hugging Face models, supporting both Vietnamese and English languages.

## Features

- Convert text to speech in Vietnamese and English
- User-friendly web interface using Gradio
- High-quality Vietnamese voice using ThanhTung/vits-vietnamese-tts model
- English voice using facebook/mms-tts-eng model
- Save generated audio to files
- Batch processing capability

## Installation

1. Clone the repository:
```bash
git clone <your-repository-url>
cd Assignment_week03
```

2. Install required packages:
```bash
pip install transformers torch soundfile gradio
```

## Usage

1. Run the application:
```bash
python tts_app.py
```

2. Open your web browser and go to:
- Local URL: http://127.0.0.1:7862
- Or use the provided public URL (when running with share=True)

3. Enter text, select language, and click "Submit" to generate speech

## Example Texts

Vietnamese:
- "Xin chào các bạn"
- "Chúc các bạn học tập tốt"

English:
- "Hello, how are you today?"
- "Welcome to our application"

## Project Structure

- `tts_app.py`: Main application file
- `output/`: Directory for saved audio files
- `requirements.txt`: List of Python dependencies

## Developer

Created by Nhatnv0603

## License

This project is open source and available under the MIT License.
