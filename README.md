# Text-to-Speech GUI

A Python desktop application that converts typed text and documents into MP3 speech using gTTS. The Tkinter interface supports several language and regional options and provides a preview of the extracted document text.

## Features

- Convert manually entered text or local TXT, PDF and DOCX documents.
- Preview extracted text before conversion.
- Select a supported language or regional variant and optionally use slow speech.
- Export MP3 audio to a user-selected destination.
- Run network-based speech synthesis on a worker thread to keep the interface responsive.
- Preserve the previous input if a file selection is canceled or loading fails.
- Write audio to a temporary file before replacing the selected output, protecting existing audio against failed synthesis.

## Requirements

- Python 3.10 or later; Python 3.11 or 3.12 recommended.
- Tkinter and a graphical desktop environment.
- Internet access for gTTS.
- gTTS, pypdf and python-docx (declared in `requirements.txt`).

On Debian or Ubuntu, install Tkinter if needed:

```bash
sudo apt install python3-tk
```

## Getting started

```bash
git clone https://github.com/AmirrezaBah/text-to-speech-gui.git
cd text-to-speech-gui
python -m venv .venv
```

Activate the environment on Windows (PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

Or on Linux/macOS:

```bash
source .venv/bin/activate
```

Install dependencies and run:

```bash
python -m pip install -r requirements.txt
python -m pip check
python main.py
```

## Usage

1. Enter text or select **Upload File** and choose a TXT, PDF or DOCX document.
2. Review the text and select a language. Enable **Slow speech** if desired.
3. Click **Convert to Speech**, confirm that text may be sent to Google, and select an MP3 output filename.
4. The status label reports conversion progress and a dialog reports success or failure.
5. Use **Remove File** to return to manual text entry. This clears the current selection, not the source file.

A successful conversion can replace an existing MP3 selected in the save dialog; an unsuccessful conversion leaves that file intact. The application does not modify the source document.

## Privacy and limitations

gTTS uses an unofficial online Google speech interface. Text is sent to Google for synthesis, not converted offline. The pinned gTTS release disables TLS certificate verification in its request implementation. Do not use this application for confidential or sensitive documents. Regional domain options do not guarantee a particular accent, and service availability may change.

- TXT files must use UTF-8 (a UTF-8 BOM is accepted).
- PDF extraction requires a readable text layer; there is no OCR or encrypted PDF support. Reading order can vary with PDF layout.
- DOCX extraction covers body paragraphs, not table cells, headers, footers or embedded images.
- Speech speed is limited to the normal/slow options supported by gTTS. The output is MP3 only; playback requires a separate player.
- Network connection and read timeouts apply per request, not to the total job. Long documents can still take time, and the window cannot be closed normally while conversion is running.
- Document parsing is synchronous and may temporarily block the interface for large files.
- This is an educational desktop application, not an offline or production speech service.

## Project structure

| File | Responsibility |
| --- | --- |
| `main.py` | Tkinter interface, document selection and worker-thread coordination |
| `languages.py` | Language codes and regional domain options |
| `speech.py` | Document extraction, input validation and MP3 output |
| `test_speech.py` | Document and export regression tests |
| `requirements.txt` | Direct Python dependencies |

## Testing

```bash
python -m unittest -v
```

The tests use temporary documents and mocked gTTS responses to cover text extraction, unsupported and empty inputs, encrypted PDFs, output validation, and protection against incomplete writes. They do not require internet access and do not verify live speech quality.

## Author

Amirreza Bahmani
