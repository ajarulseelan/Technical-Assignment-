# Medical Audio Transcription & SOAP Generator

## Overview
This project transcribes medical dictation audio using Whisper (local model)
and converts the transcript into a structured SOAP note using Ollama (Llama3).

## Requirements
- Python 3.10
- ffmpeg
- Ollama
- Whisper

## Setup

1. Create virtual environment:
   python -m venv venv
   venv\Scripts\activate

2. Install dependencies:
   pip install openai-whisper

3. Install Ollama and pull model:
   ollama pull llama3

## Run

Transcription:
   python transcribe.py

SOAP Generation:
   python soap_generator.py

## Output Files
- transcript.txt
- soap_note.json
