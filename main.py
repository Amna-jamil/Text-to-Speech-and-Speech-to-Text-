import tkinter as tk
from tkinter import scrolledtext
import speech_recognition as sr
from gtts import gTTS
import os
import pyttsx3
import nltk
from nltk.sentiment import SentimentIntensityAnalyzer
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
import threading

# NLTK data
nltk.download('vader_lexicon')
nltk.download('punkt')
nltk.download('stopwords')

# NLP PROCESSING 
def analyze_text(text):
    sia = SentimentIntensityAnalyzer()
    sentiment = sia.polarity_scores(text)

    stop_words = set(stopwords.words('english'))
    words = word_tokenize(text)
    keywords = [w for w in words if w.isalnum() and w.lower() not in stop_words]

    result = "\n--- NLP Analysis ---\n"
    result += f"Sentiment: {sentiment}\n"
    result += f"Keywords: {', '.join(keywords)}\n"
    return result

# SPEECH TO TEXT 
recording = False  # global flag for recording
stop_flag = False  # global flag for stopping

def speech_to_text():
    global recording, stop_flag
    recording = True
    stop_flag = False
    recognizer = sr.Recognizer()
    output_box.insert(tk.END, "\n Listening...\n")
    window.update()

    with sr.Microphone() as source:
        while recording and not stop_flag:
            try:
                audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)
                text = recognizer.recognize_google(audio)
                output_box.insert(tk.END, f"🗣 You said: {text}\n")
                output_box.insert(tk.END, analyze_text(text))
                window.update()
            except sr.WaitTimeoutError:
                continue
            except:
                output_box.insert(tk.END, "Could not understand audio try Again.\n")
                window.update()

def pause_recording():
    global recording
    recording = False
    output_box.insert(tk.END, " Recording paused...\n")

def resume_recording():
    global recording, stop_flag
    if not recording:
        recording = True
        output_box.insert(tk.END, " Recording resumed...\n")
        # start a new thread to continue recording
        threading.Thread(target=speech_to_text, daemon=True).start()

def stop_recording():
    global recording, stop_flag
    recording = False
    stop_flag = True
    output_box.insert(tk.END, " Recording stopped.\n")

# TEXT TO SPEECH 
def text_to_speech():
    text = input_box.get("1.0", tk.END).strip()
    if text == "":
        output_box.insert(tk.END, "⚠ Enter text first.\n")
        return

    tts = gTTS(text)
    tts.save("tts_output.mp3")
    output_box.insert(tk.END, f" Speaking: {text}\n")
    os.system("start tts_output.mp3")

#  OFFLINE TTS 
def offline_tts():
    text = input_box.get("1.0", tk.END).strip()
    if text == "":
        output_box.insert(tk.END, " Enter text first.\n")
        return

    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()
    output_box.insert(tk.END, " Offline TTS Complete.\n")

#GUI DESIGN 
window = tk.Tk()
window.title("Speech & NLP Analyzer")
window.geometry("780x650")
window.configure(bg="#1e1e1e")

title = tk.Label(window, text="Speech-to-Text & Text-to-Speech NLP System",
                 font=("Arial", 16, "bold"), bg="#1e1e1e", fg="white")
title.pack(pady=10)

# Input box
input_box = scrolledtext.ScrolledText(window, width=70, height=6, font=("Arial", 12))
input_box.pack(pady=10)

# Buttons
btn_frame = tk.Frame(window, bg="#1e1e1e")
btn_frame.pack()

stt_btn = tk.Button(btn_frame, text=" Start Recording", font=("Arial", 12),
                    width=20, command=lambda: threading.Thread(target=speech_to_text, daemon=True).start(),
                    bg="#2ecc71", fg="white")
stt_btn.grid(row=0, column=0, padx=10, pady=10)

pause_btn = tk.Button(btn_frame, text="⏸ Pause Recording", font=("Arial", 12),
                      width=20, command=pause_recording, bg="#f1c40f", fg="white")
pause_btn.grid(row=0, column=1, padx=10, pady=10)

resume_btn = tk.Button(btn_frame, text=" Resume Recording", font=("Arial", 12),
                       width=20, command=resume_recording, bg="#e67e22", fg="white")
resume_btn.grid(row=0, column=2, padx=10, pady=10)

stop_btn = tk.Button(btn_frame, text=" Stop Recording", font=("Arial", 12),
                     width=20, command=stop_recording, bg="#e74c3c", fg="white")
stop_btn.grid(row=0, column=3, padx=10, pady=10)

tts_btn = tk.Button(btn_frame, text=" Text to Speech", font=("Arial", 12),
                    width=20, command=text_to_speech, bg="#3498db", fg="white")
tts_btn.grid(row=1, column=0, padx=10, pady=10)

offline_btn = tk.Button(btn_frame, text=" Offline TTS", font=("Arial", 12),
                        width=20, command=offline_tts, bg="#9b59b6", fg="white")
offline_btn.grid(row=1, column=1, padx=10, pady=10)

# Output box
output_box = scrolledtext.ScrolledText(window, width=70, height=15, font=("Arial", 12))
output_box.pack(pady=10)

window.mainloop()
