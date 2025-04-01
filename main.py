import tkinter as tk
from tkinter import ttk
from languages import languages_accents
from tkinter import filedialog
from PyPDF2 import PdfReader
from tkinter import messagebox
import docx

#All Languages Full Name
all_languages = [language[0] for language in languages_accents]

#Global Variable
reader_pdf = None
file_opened_txt = None
doc = None

#Constants
SCREEN_BACKGROUND_COLOR = '#8174A0'
USER_FONT = ("Kristen ITC", 16)
BUTTON_FONT = ("Kristen ITC", 16, 'bold')
BUTTON_COLOR = '#EFB6C8'
USER_ENTRY_BACKGROUND = '#FFD2A0'
COMBOBOX_FONT = ("Kristen ITC", 12)
DELETE_BUTTON_COLOR = '#E83F25'

#Screen (Window, Root)
root = tk.Tk()
root.title('Text-to-Speech Converter')
root.config(width = 800, height = 500,
            bg = SCREEN_BACKGROUND_COLOR,
            pady = 20, padx = 20)

#User Text Entry
user_entry = tk.Text(font = USER_FONT,
                     height = 10, width = 60, border = 4,
                     relief = 'sunken', bg = USER_ENTRY_BACKGROUND,
                     wrap = 'word', pady = 10, padx = 20)
user_entry.insert('end', 'Write Your Text Here / '
                         'If a File is Uploaded, the File Path '
                         'will be Shown Here.')
user_entry.grid(column = 0, row = 0, pady = 10, padx = 10, rowspan = 3)

#Choose Language Label
language_label = tk.Label(text = 'Language:', font = USER_FONT,
                          highlightthickness = 0, bg = SCREEN_BACKGROUND_COLOR,
                          border = 0)
language_label.grid(column = 1, row = 0, padx = 10, sticky = 'w')

#Choose Language Combobox
language_combobox = ttk.Combobox(values = all_languages, width = 30, justify = 'center',
                                 font = COMBOBOX_FONT, state = 'readonly')
language_combobox.grid(column = 1, row = 1, padx = 10, sticky = 'w')

#Delete File Function
def delete_file():
    global doc, reader_pdf, file_opened_txt
    user_entry.config(state = 'normal')
    user_entry.delete('1.0', 'end')
    user_entry.insert('end', 'Write Your Text Here / '
                             'If a File is Uploaded, the File Path '
                             'will be Shown Here.')
    delete_file_button.grid_forget()
    doc = None
    reader_pdf = None
    file_opened_txt = None


#Delete File Button
delete_file_button = tk.Button(text ='Delete File', font = BUTTON_FONT,
                               bg = DELETE_BUTTON_COLOR, border = 4,
                               relief = 'sunken', command = delete_file)

#Clear Text Widget
def clear_text_widget(file_path):
    user_entry.config(state='normal')
    user_entry.delete('1.0', 'end')
    user_entry.insert('end', f'Uploaded File: {file_path}')
    user_entry.config(state='disabled')
    delete_file_button.grid(column=1, row=3, sticky='w',
                            padx=10, pady=10)

#Upoload File Function
def upload_file():
    global reader_pdf, file_opened_txt, doc
    file_path = filedialog.askopenfilename()

    if file_path.lower().endswith('.pdf'):
        reader_pdf = PdfReader(file_path)
        clear_text_widget(file_path = file_path)

    elif file_path.lower().endswith('.txt'):
        with open(file_path, encoding = 'UTF-8') as file:
            file_opened_txt = file.read()
        clear_text_widget(file_path = file_path)

    elif file_path.lower().endswith('.docx'):
        doc = docx.Document(file_path)
        clear_text_widget(file_path = file_path)

    elif file_path == '':
        return

    else:
        messagebox.showinfo(title = 'File Format Not Supported',
                            message = 'Please Upload a .txt or a .pdf File.')

#Upload a File Button
upload_file_button = tk.Button(text ='Upload File', font = BUTTON_FONT,
                               bg = BUTTON_COLOR, border = 4,
                               relief = 'sunken', command = upload_file)
upload_file_button.grid(column = 1, row = 2, sticky ='w',
                        padx = 10, pady = 10)

#Convert to Speech Function

#Convert to Speech Button
tts_button = tk.Button(text = 'Convert to\n'
                              'Speech', font = BUTTON_FONT,
                        bg = BUTTON_COLOR, border = 4,
                        relief = 'sunken')
tts_button.grid(column = 1, row = 2, sticky = 'e',
                pady = 10, padx = 10)

root.mainloop()