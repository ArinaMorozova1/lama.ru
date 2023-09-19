from django.shortcuts import render

from tkinter import Tk, Frame, Scrollbar, Label, END, Entry, Text, VERTICAL, Button, RIGHT, LEFT, Y

class ChatWindow:
    def __init__(self):
        self.root = Tk()
        self.root.title("Chat")
        
        self.chat_frame = Frame(self.root)
        self.chat_frame.pack(pady=10)
        
        self.scrollbar = Scrollbar(self.chat_frame)
        self.scrollbar.pack(side=RIGHT, fill=Y)
        
        self.chat_text = Text(self.chat_frame, width=50, height=20,
                              yscrollcommand=self.scrollbar.set)
        self.chat_text.pack(side=LEFT)
        
        self.scrollbar.config(command=self.chat_text.yview)
        
        self.message_label = Label(self.root, text="Message:")
        self.message_label.pack(pady=10)
        
        self.message_entry = Entry(self.root, width=50)
        self.message_entry.pack()
        
        self.send_button = Button(self.root, text="Send", command=self.send_message)
        self.send_button.pack(pady=10)

    def send_message(self):
        message = self.message_entry.get()
        
        if message:
            # Добавляем сообщение в окно чата
            self.chat_text.insert(END, "You: " + message + "\n")
            
            # Очищаем поле ввода сообщения
            self.message_entry.delete(0, END)

if __name__ == "__main__":
    chat_window = ChatWindow()
    chat_window.root.mainloop()

