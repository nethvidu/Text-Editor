"""
Author 
Name-  Garima Choudhary, 
Email- garima0224.be20@chitkara.edu.in]

"""
from tkinter import *
from gtts import gTTS 
 
import os 

def server_send(content_type, content):
    try:
        import json as _json, socket as _socket
        payload = _json.dumps({"type": content_type, "content": content}).encode("utf-8")
        host = _socket.gethostbyname(_socket.gethostname())
        with _socket.create_connection((host, 8080), timeout=1) as sock:
            sock.sendall(str(len(payload)).encode("ascii") + b"\n" + payload)
    except Exception:
        pass

root = Tk() 

frame1 = Frame(root, bg = "LightBlue1",  height = "150") 

frame1.pack(fill = X) 
  
  
frame2 = Frame(root,  bg = "lightgreen",  height = "750") 
frame2.pack(fill=X) 
  

label = Label(frame1, text = "Text to Speech",  font = "bold, 30", bg = "LightBlue1") 
  
label.place(x = 180, y = 70) 
  
entry = Entry(frame2, width = 45,  bd = 4, font = 14) 
  
entry.place(x = 130, y = 52) 
entry.insert(0, "") 
  
def play(): 
 
    language = "en"
  

    myobj = gTTS(text = entry.get(), lang = language,  slow = False) 
  
    myobj.save("convert.wav") 
    os.system("convert.wav") 
 
btn = Button(frame2, text = "SUBMIT", width = "15", pady = 10, font = "bold, 15",  command = play, bg='khaki') 
  
btn.place(x = 250,  y = 130) 

root.title("text_to_speech_convertor") 
  

root.geometry("650x550+350+200") 

server_send("UI_show", "EOF")
root.mainloop()
