import tkinter as tk
from tkinter import ttk
from languages import languages_accents

#All Languages Full Name
all_languages = [language[0] for language in languages_accents]

#Constants
SCREEN_BACKGROUND_COLOR = '#8174A0'
USER_FONT = ("Kristen ITC", 16)
BUTTON_FONT = ("Kristen ITC", 16, 'bold')
BUTTON_COLOR = '#EFB6C8'
USER_ENTRY_BACKGROUND = '#FFD2A0'
COMBOBOX_FONT = ("Kristen ITC", 12)

#Screen (Window, Root)
root = tk.Tk()
root.title('Text-to-Speech Converter')
root.config(width = 800, height = 500,
            bg = SCREEN_BACKGROUND_COLOR,
            pady = 20, padx = 20)

#User Text Entry
user_entry = tk.Text(font = USER_FONT,
                     height = 10, width = 40, border = 4,
                     relief = 'sunken', bg = USER_ENTRY_BACKGROUND)
user_entry.grid(column = 0, row = 0, pady = 10, padx = 10, rowspan = 3)

#Choose Language Label
language_label = tk.Label(text = 'Language:', font = USER_FONT,
                          highlightthickness = 0, bg = SCREEN_BACKGROUND_COLOR,
                          border = 0)
language_label.grid(column = 1, row = 0, padx = 10, sticky = 'w')

#Choose Language Combobox
language_combobox = ttk.Combobox(values = all_languages, width = 30, justify = 'center',
                                 font = COMBOBOX_FONT, state = 'readonly')
language_combobox.grid(column = 1, row = 1, pady = 10, padx = 10, sticky = 'w')


#Upload a File Button
upload_file_button = tk.Button(text ='Upload File', font = BUTTON_FONT,
                               bg = BUTTON_COLOR, border = 4,
                               relief = 'sunken')
upload_file_button.grid(column = 0, row = 3, sticky ='w',
                        padx = 10, pady = 10)

#Convert to Speech Button
tts_button = tk.Button(text = 'Convert to\n'
                              'Speech', font = BUTTON_FONT,
                        bg = BUTTON_COLOR, border = 4,
                        relief = 'sunken')
tts_button.grid(column = 1, row = 3, sticky = 'e',
                pady = 10, padx = 10)








root.mainloop()