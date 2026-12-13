import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from docx import Document
from pypdf import PdfWriter
from speech import read_document, save_speech


class SpeechTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.base = Path(directory.name)

    def test_txt(self):
        path = self.base / 'message.TXT'
        path.write_text('  Bonjour, café!  ', encoding='utf-8-sig')
        self.assertEqual(read_document(path), 'Bonjour, café!')

    def test_docx(self):
        path = self.base / 'message.docx'
        doc = Document()
        doc.add_paragraph('First paragraph.')
        doc.add_paragraph('Second paragraph.')
        doc.save(path)
        self.assertEqual(read_document(path), 'First paragraph.\nSecond paragraph.')

    def test_blank_pdf(self):
        path = self.base / 'blank.pdf'
        writer = PdfWriter()
        writer.add_blank_page(width=100, height=100)
        with path.open('wb') as stream:
            writer.write(stream)
        with self.assertRaisesRegex(ValueError, 'No readable text'):
            read_document(path)

    def test_encrypted_pdf(self):
        path = self.base / 'encrypted.pdf'
        writer = PdfWriter()
        writer.add_blank_page(width=100, height=100)
        writer.encrypt('password')
        with path.open('wb') as stream:
            writer.write(stream)
        with self.assertRaisesRegex(ValueError, 'Encrypted'):
            read_document(path)

    def test_empty_and_unsupported(self):
        path = self.base / 'empty.txt'
        path.write_text(' \n')
        with self.assertRaises(ValueError):
            read_document(path)
        with self.assertRaises(ValueError):
            read_document(self.base / 'image.png')

    def test_successful_export(self):
        target = self.base / 'result.mp3'
        with patch('speech.gTTS') as service:
            service.return_value.save.side_effect = lambda path: Path(path).write_bytes(b'fake audio')
            save_speech(' Hello ', target, 'en', 'com', True)
            service.assert_called_once_with(text='Hello', lang='en', tld='com', slow=True, timeout=(5, 30))
        self.assertEqual(target.read_bytes(), b'fake audio')
        self.assertEqual(list(self.base.iterdir()), [target])

    def test_failed_export_preserves_existing_file(self):
        target = self.base / 'result.mp3'
        target.write_bytes(b'original')
        def fail(path):
            Path(path).write_bytes(b'partial')
            raise OSError('network error')
        with patch('speech.gTTS') as service:
            service.return_value.save.side_effect = fail
            with self.assertRaises(OSError):
                save_speech('Hello', target, 'en')
        self.assertEqual(target.read_bytes(), b'original')
        self.assertEqual(list(self.base.iterdir()), [target])

    def test_empty_audio(self):
        target = self.base / 'result.mp3'
        with patch('speech.gTTS'), self.assertRaises(OSError):
            save_speech('Hello', target, 'en')
        self.assertFalse(target.exists())
        self.assertFalse(list(self.base.iterdir()))

    def test_invalid_export(self):
        with patch('speech.gTTS') as service:
            for text, path in [(' ', 'empty.mp3'), ('Hello', 'wrong.txt')]:
                with self.assertRaises(ValueError):
                    save_speech(text, self.base / path, 'en')
            service.assert_not_called()


if __name__ == '__main__':
    unittest.main()
