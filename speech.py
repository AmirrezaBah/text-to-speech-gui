"""Document extraction and safe MP3 export."""

import os
import tempfile
from pathlib import Path

from docx import Document
from gtts import gTTS
from pypdf import PdfReader


def read_document(path):
    path = Path(path)
    suffix = path.suffix.lower()
    if suffix == '.txt':
        text = path.read_text(encoding='utf-8-sig')
    elif suffix == '.pdf':
        with path.open('rb') as stream:
            reader = PdfReader(stream)
            if reader.is_encrypted:
                raise ValueError('Encrypted PDFs are not supported.')
            text = '\n'.join(page.extract_text() or '' for page in reader.pages)
    elif suffix == '.docx':
        document = Document(path)
        text = '\n'.join(paragraph.text for paragraph in document.paragraphs)
    else:
        raise ValueError('Choose a TXT, PDF or DOCX file.')
    if not text.strip():
        raise ValueError('No readable text found. Scanned PDFs require OCR first.')
    return text.strip()


def save_speech(text, destination, language, domain='com', slow=False):
    text = text.strip()
    if not text:
        raise ValueError('Enter text or upload a document first.')
    destination = Path(destination)
    if destination.suffix.lower() != '.mp3':
        raise ValueError('Choose an .mp3 output filename.')
    # Write beside the destination, then replace it only after successful synthesis.
    fd, temporary = tempfile.mkstemp(suffix='.mp3', dir=destination.parent)
    os.close(fd)
    try:
        gTTS(text=text, lang=language, tld=domain, slow=slow,
             timeout=(5, 30)).save(temporary)
        if not Path(temporary).stat().st_size:
            raise OSError('The speech service returned an empty audio file.')
        os.replace(temporary, destination)
    finally:
        Path(temporary).unlink(missing_ok=True)
