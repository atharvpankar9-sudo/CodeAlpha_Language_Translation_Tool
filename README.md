# CodeAlpha Language Translation Tool

A beginner-friendly web application that translates text between supported languages.

## Features
- Text input and source/target language selection
- Automatic source-language detection
- Translation result displayed in the app
- Result can be selected and copied
- Simple error handling

## Requirements
- Python 3.9 or newer
- Internet connection (translation is performed by an online service)

## Setup
```bash
python -m venv .venv
```
Windows:
```bash
.venv\Scripts\activate
```
macOS/Linux:
```bash
source .venv/bin/activate
```
Install packages and run:
```bash
pip install -r requirements.txt
streamlit run app.py
```
Open the local URL shown in the terminal (usually http://localhost:8501).

## How it works
The Streamlit interface collects the text and language choices. `deep-translator` sends the translation request to Google Translate and the translated result is shown in the app.

## Limitations
- Internet access is required.
- The translation service may apply usage limits or change its behavior.
- Do not submit confidential or personal information.

## Internship task
CodeAlpha AI Internship — Task 1: Language Translation Tool.
