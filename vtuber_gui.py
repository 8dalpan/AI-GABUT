import tkinter as tk
from tkinter import scrolledtext
import requests
from PIL import Image, ImageTk

# fungsi AI
def ask_ai(prompt):
    url = "http://localhost:11434/api/generate"
    data = {
        "model": "tinyllama",
        "prompt": prompt,
        "stream": False
    }
    r = requests.post(url, json=data)
    return r.json()["response"]

# fungsi kirim chat
def send():
    user = entry.get()
    
    if user == "":
        return
    
    chat.insert(tk.END, "Kamu:\n" + user + "\n\n")
    
    jawab = ask_ai(user)
    
    chat.insert(tk.END, "VTuber:\n" + jawab + "\n\n")
    
    entry.delete(0, tk.END)

# window utama
root = tk.Tk()
root.title("VTuber AI")
root.geometry("700x500")

# avatar kiri
frame_left = tk.Frame(root)
frame_left.pack(side=tk.LEFT, padx=10, pady=10)

img = Image.open("avatar.png")
img = img.resize((250,250))
photo = ImageTk.PhotoImage(img)

avatar = tk.Label(frame_left, image=photo)
avatar.pack()

# chat kanan
frame_right = tk.Frame(root)
frame_right.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

chat = scrolledtext.ScrolledText(frame_right)
chat.pack(fill=tk.BOTH, expand=True)

entry = tk.Entry(frame_right)
entry.pack(fill=tk.X)

button = tk.Button(frame_right, text="Send", command=send)
button.pack()

root.mainloop()
