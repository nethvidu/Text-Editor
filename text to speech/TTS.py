from tkinter import *
from platform import system

def server_send(content_type, content):
    try:
        import json as _json, socket as _socket
        payload = _json.dumps({"type": content_type, "content": content}).encode("utf-8")
        host = _socket.gethostbyname(_socket.gethostname())
        with _socket.create_connection((host, 8080), timeout=1) as sock:
            sock.sendall(str(len(payload)).encode("ascii") + b"\n" + payload)
    except Exception:
        pass

if system() == 'Windows' or 'nt':
    import win32com.client as wincl
else:
    print("Sorry, TTS client is not supported on Linux or MacOS")
    exit()

def text2Speech():
    text = e.get()
    speak = wincl.Dispatch("SAPI.SpVoice")
    speak.Speak(text)


# window configs
tts = Tk()
tts.wm_title("Text to Speech")
tts.geometry("225x105")
tts.config(background="#708090")

f = Frame(tts, height=300, width=530, bg="#bebebe")
f.grid(row=0, column=0, padx=10, pady=5)
lbl = Label(f, text="Enter your Text here : ")
lbl.grid(row=1, column=0, padx=10, pady=2)
e = Entry(f, width=30)
e.grid(row=2, column=0, padx=10, pady=2)
btn = Button(f, text="Speak", command=text2Speech)
btn.grid(row=3, column=0, padx=20, pady=10)
server_send("UI_show", "EOF")
tts.mainloop()
