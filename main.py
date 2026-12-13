import queue
import threading
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from pathlib import Path

from gtts.lang import tts_langs
from languages import languages_accents
from speech import read_document, save_speech

SCREEN_BACKGROUND_COLOR = '#8174A0'
USER_FONT = ('Kristen ITC', 16)
BUTTON_FONT = ('Kristen ITC', 16, 'bold')
BUTTON_COLOR = '#EFB6C8'
USER_ENTRY_BACKGROUND = '#FFD2A0'
COMBOBOX_FONT = ('Kristen ITC', 12)
DELETE_BUTTON_COLOR = '#E83F25'


def main():
    root = tk.Tk()
    root.title('Text-to-Speech Converter')
    root.config(bg=SCREEN_BACKGROUND_COLOR, pady=20, padx=20)
    root.columnconfigure(0, weight=1)
    root.rowconfigure(0, weight=1)

    supported = tts_langs()
    voices = {name: (code, domain) for name, code, domain in languages_accents
              if code in supported}
    if not voices:
        voices = {'English': ('en', 'com')}
    selected_language = tk.StringVar(value='English (United States)' if
                                     'English (United States)' in voices else next(iter(voices)))
    slow = tk.BooleanVar(value=False)
    status = tk.StringVar(value='Enter text or upload a TXT, PDF or DOCX file.')
    document_text = None
    busy = False
    results = queue.Queue()

    user_entry = tk.Text(root, font=USER_FONT, height=10, width=60, border=4,
                         relief='sunken', bg=USER_ENTRY_BACKGROUND, wrap='word',
                         pady=10, padx=20)
    user_entry.grid(column=0, row=0, rowspan=5, sticky='nsew', padx=10, pady=10)
    tk.Label(root, text='Language:', font=USER_FONT, bg=SCREEN_BACKGROUND_COLOR).grid(
        column=1, row=0, padx=10, sticky='sw')
    language_combobox = ttk.Combobox(root, values=list(voices), width=30,
                                     textvariable=selected_language, font=COMBOBOX_FONT,
                                     state='readonly')
    language_combobox.grid(column=1, row=1, padx=10, sticky='w')
    slow_button = tk.Checkbutton(root, text='Slow speech', variable=slow,
                                 bg=SCREEN_BACKGROUND_COLOR)
    slow_button.grid(column=1, row=2, sticky='w', padx=10)

    def upload_file():
        nonlocal document_text
        path = filedialog.askopenfilename(filetypes=[('Documents', '*.txt *.pdf *.docx'),
                                                      ('All files', '*.*')])
        if not path:
            return
        try:
            text = read_document(path)
        except Exception as error:
            # Parser libraries can raise several document-specific exceptions.
            messagebox.showerror('Upload failed', str(error))
            return
        if document_text is None and user_entry.get('1.0', 'end-1c').strip():
            if not messagebox.askyesno('Replace text?', 'Replace the current typed text?'):
                return
        document_text = text
        user_entry.config(state='normal')
        user_entry.delete('1.0', 'end')
        user_entry.insert('1.0', f'Uploaded file: {Path(path).name}\n\n{text}')
        user_entry.config(state='disabled')
        remove_button.config(state='normal')
        status.set(f'Loaded {Path(path).name} ({len(text):,} characters).')

    def remove_file():
        nonlocal document_text
        document_text = None
        user_entry.config(state='normal')
        user_entry.delete('1.0', 'end')
        remove_button.config(state='disabled')
        status.set('Enter text or upload a document.')

    def set_busy(value):
        nonlocal busy
        busy = value
        state = 'disabled' if value else 'normal'
        upload_button.config(state=state)
        convert_button.config(state=state)
        slow_button.config(state=state)
        remove_button.config(state='normal' if not value and document_text is not None else 'disabled')
        user_entry.config(state='disabled' if value or document_text is not None else 'normal')
        language_combobox.config(state='disabled' if value else 'readonly')

    def poll_result():
        try:
            success, message = results.get_nowait()
        except queue.Empty:
            root.after(100, poll_result)
            return
        set_busy(False)
        status.set('Conversion complete.' if success else 'Conversion failed. You can try again.')
        if success:
            messagebox.showinfo('MP3 saved', message)
        else:
            messagebox.showerror('Conversion failed', message)

    def convert_to_speech():
        if busy:
            return
        text = document_text if document_text is not None else user_entry.get('1.0', 'end-1c')
        if not text.strip():
            messagebox.showerror('No text', 'Enter text or upload a document first.')
            return
        if not messagebox.askyesno('Online speech service',
                                   'The text will be sent to Google for speech synthesis. Do not send sensitive or confidential text. Continue?'):
            return
        destination = filedialog.asksaveasfilename(defaultextension='.mp3',
                                                   filetypes=[('MP3 audio', '*.mp3')])
        if not destination:
            return
        language, domain = voices[selected_language.get()]
        slow_speech = slow.get()
        set_busy(True)
        status.set('Converting to speech. Please wait…')

        def worker():
            try:
                save_speech(text, destination, language, domain, slow_speech)
            except Exception as error:
                results.put((False, str(error)))
            else:
                results.put((True, destination))

        threading.Thread(target=worker, daemon=True).start()
        root.after(100, poll_result)

    upload_button = tk.Button(root, text='Upload File', font=BUTTON_FONT,
                              bg=BUTTON_COLOR, command=upload_file)
    upload_button.grid(column=1, row=3, sticky='w', padx=10, pady=10)
    remove_button = tk.Button(root, text='Remove File', font=BUTTON_FONT,
                              bg=DELETE_BUTTON_COLOR, command=remove_file, state='disabled')
    remove_button.grid(column=1, row=4, sticky='w', padx=10, pady=10)
    convert_button = tk.Button(root, text='Convert to Speech', font=BUTTON_FONT,
                               bg=BUTTON_COLOR, command=convert_to_speech)
    convert_button.grid(column=0, row=5, sticky='w', padx=10, pady=10)
    tk.Label(root, textvariable=status, bg=SCREEN_BACKGROUND_COLOR, wraplength=650,
             justify='left').grid(column=0, row=6, columnspan=2, sticky='w', padx=10)

    def close_app():
        if busy:
            messagebox.showinfo('Conversion in progress', 'Wait for the current conversion to finish before closing.')
        else:
            root.destroy()

    root.protocol('WM_DELETE_WINDOW', close_app)
    root.mainloop()


if __name__ == '__main__':
    main()
