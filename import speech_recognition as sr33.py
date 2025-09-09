import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import os

# Initialize text-to-speech engine
engine = pyttsx3.init('sapi5')
engine.setProperty('voice', engine.getProperty('voices')[0].id)  # Set voice

# Initialize Recognizer
recognizer = sr.Recognizer()

# Function to make the assistant speak
def speak(text):
    engine.say(text)
    engine.runAndWait()

# Function to recognize speech from microphone
def take_command():
    hour = datetime.datetime.now().hour
    if 0 <= hour < 12:
        greeting = "Good Morning!"
    elif 12 <= hour < 16:
        greeting = "Good Afternoon!"
    else:
        greeting = "Good Evening!"

    speak(greeting)
    speak("I am your voice assistant. How may I assist you?")

    with sr.Microphone() as source:
        status_label.config(text="Listening...")
        root.update()
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        status_label.config(text="Recognizing...")
        query = recognizer.recognize_google(audio, language="en-in")
        text_box.delete("1.0", tk.END)
        text_box.insert(tk.END, query)
        execute_command(query.lower())
    except sr.UnknownValueError:
        messagebox.showerror("Error", "Could not understand the audio.")
    except sr.RequestError:
        messagebox.showerror("Error", "Could not request results from Google API.")

# Function to execute voice commands
def execute_command(query):
    if "open youtube" in query:
        speak("Opening YouTube")
        webbrowser.open("youtube.com")
    elif "open google" in query:
        speak("Opening Google")
        webbrowser.open("google.com")
    elif "time" in query:
        str_time = datetime.datetime.now().strftime("%H:%M:%S")
        text_box.delete("1.0", tk.END)
        text_box.insert(tk.END, f"Current Time: {str_time}")
        speak(f"The time is {str_time}")
    else:
        speak("Sorry, I couldn't understand. Please try again.")

# Function to record audio from microphone
def record_audio():
    with sr.Microphone() as source:
        status_label.config(text="Recording... Speak now!")
        root.update()
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)
        status_label.config(text="Recording Complete.")
        return audio

# Function to convert speech to text
def speech_to_text(audio):
    try:
        text = recognizer.recognize_google(audio)
        text_box.delete("1.0", tk.END)
        text_box.insert(tk.END, text)
        status_label.config(text="Speech-to-Text Conversion Done!")
    except sr.UnknownValueError:
        messagebox.showerror("Error", "Could not understand the audio.")
    except sr.RequestError:
        messagebox.showerror("Error", "Could not request results from Google API.")

# Function to record and convert speech
def record_and_convert():
    audio_data = record_audio()
    speech_to_text(audio_data)

# Function to upload and process an audio file
def upload_audio():
    file_path = filedialog.askopenfilename(filetypes=[("WAV Files", "*.wav")])
    if not file_path:
        return  # If no file is selected, do nothing
    status_label.config(text=f"Processing: {os.path.basename(file_path)}")
    with sr.AudioFile(file_path) as source:
        audio = recognizer.record(source)  # Read entire file
        speech_to_text(audio)

# Create Tkinter Window
root = tk.Tk()
root.title("Speech-to-Text Conversion")
root.geometry("600x600")

# Function to reset text fields
def reset_fields():
    text_box.delete("1.0", tk.END)

# Set Background Image
bg_image = Image.open(r"C:\Users\anany\OneDrive\Desktop\python\WhatsApp Image 2025-02-23 at 17.22.22_d51a609d.jpg")
bg_image = bg_image.resize((700, 700), Image.Resampling.LANCZOS)
bg_photo = ImageTk.PhotoImage(bg_image)
bg_label = tk.Label(root, image=bg_photo)
bg_label.place(relwidth=1, relheight=1)

# UI Elements
title_label = tk.Label(root, text="Speech-to-Text Converter with Voice Assistant",
                       font=("Arial", 17, "bold"), bg="lightblue")
title_label.pack(pady=10)

record_button = tk.Button(root, text="🎙 Record Audio", command=record_and_convert,
                          font=("Arial", 12), fg="white", bg="blue")
upload_button = tk.Button(root, text="📂 Upload Audio", command=upload_audio,
                          font=("Arial", 12), fg="white", bg="red")
voice_assist_button = tk.Button(root, text="🗣 Voice Assistant",
                                command=take_command, font=("Arial", 12), fg="white", bg="green")
reset_button = tk.Button(root, text="🔄 Reset", command=reset_fields,
                         font=("Arial", 12), fg="white", bg="gray")
status_label = tk.Label(root, text="Press a button to start", font=("Arial", 10),
                        bg="yellow")
text_box = tk.Text(root, height=10, width=60)

# Layout
record_button.pack(pady=10)
upload_button.pack(pady=10)
voice_assist_button.pack(pady=10)
status_label.pack(pady=5)
text_box.pack(pady=10)

# Run the application
root.mainloop()
