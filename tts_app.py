from transformers import VitsModel, AutoTokenizer
import torch
import gradio as gr
import os
import soundfile as sf

def save_audio(waveform, sampling_rate, filename):
    try:
        os.makedirs('output', exist_ok=True)
        filepath = os.path.join('output', filename)
        sf.write(filepath, waveform, sampling_rate)
        print(f"Audio saved successfully to {filepath}")
        return True
    except Exception as e:
        print(f"Error saving audio: {str(e)}")
        return False

def text_to_speech_ui(text, language="Vietnamese"):
    try:
        # Select the appropriate model and tokenizer based on language
        if language == "Vietnamese":
            current_model = model
            current_tokenizer = tokenizer
        else:  # English
            current_model = en_model
            current_tokenizer = en_tokenizer
            
        # Tokenize the input text
        inputs = current_tokenizer(text, return_tensors="pt")
        
        # Generate the audio waveform
        with torch.no_grad():
            output = current_model(**inputs).waveform
            
        waveform = output.numpy()[0]  # Get the first waveform
        sample_rate = current_model.config.sampling_rate
        
        return (sample_rate, waveform)
    
    except Exception as e:
        raise gr.Error(f"Error generating speech: {str(e)}")

if __name__ == "__main__":
    print("Loading models... This might take a few minutes.")
    
    # Load Vietnamese model
    model = VitsModel.from_pretrained("facebook/mms-tts-vie")
    tokenizer = AutoTokenizer.from_pretrained("facebook/mms-tts-vie")
    
    # Load English model
    en_model = VitsModel.from_pretrained("facebook/mms-tts-eng")
    en_tokenizer = AutoTokenizer.from_pretrained("facebook/mms-tts-eng")
    
    print("Models loaded successfully!")

    # Create the Gradio interface
    iface = gr.Interface(
        fn=text_to_speech_ui,
        inputs=[
            gr.Textbox(label="Enter text to convert to speech", lines=3),
            gr.Radio(["Vietnamese", "English"], label="Select Language", value="Vietnamese")
        ],
        outputs=gr.Audio(label="Generated Speech"),
        title="Text-to-Speech Converter by Nhatnv0603",
        description="Convert text to speech in Vietnamese or English using Hugging Face models.",
        examples=[
            ["Xin chào các bạn", "Vietnamese"],
            ["Hello, how are you today?", "English"],
            ["Chúc các bạn học tập tốt", "Vietnamese"],
            ["Welcome to our application", "English"]
        ]
    )

    # Launch the interface with public link
    iface.launch(share=True)
