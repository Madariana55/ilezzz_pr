from tkinter import *  

def close_window():
    root.destroy()  


root = Tk()
frame = Frame(root)
frame.pack()
bottomframe = Frame(root)
bottomframe.pack( side = BOTTOM )
redbutton = Button(frame, text="Просмотрите и выберите PDF-файл, который вы хотите обработать.", fg="blue", command=close_window)  
redbutton.pack( side = LEFT)

Label(root, text='ARCH Project: Audiobook', font=('Comic Sans MS', 25)).pack(side=TOP, pady=10)

photo = PhotoImage(file=r"C:\\Users\\Gitler\\OneDrive\\Desktop\\projectt\\AudiobookGUICanvas2.gif")  
Button(root, image=photo).pack(side=TOP) 
root.mainloop()

import pyttsx3
import PyPDF2
from tkinter.filedialog import askopenfilename

engine = pyttsx3.init()  
rate = engine.getProperty('rate')
print(rate)  
engine.setProperty('rate', 185)   
volume = engine.getProperty('volume')
print(volume)  
engine.setProperty('volume', 1.0)  
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)

book = askopenfilename()
if book:
    pdf_reader = PyPDF2.PdfReader(book)
    
    pages_count = len(pdf_reader.pages)

    for page_num in range(pages_count):
        page = pdf_reader.pages[page_num]
        text = page.extract_text()
        
        engine.say(text)
        engine.runAndWait()
        

    engine.save_to_file(text, 'Audiobook_created_by_madina.mp3')
    engine.runAndWait()
print("Ваш файл аудиокниги был сгенерирован в формате mp3. Чтобы получить файл, проверьте каталог файлов проекта.")