import tkinter as tk
from tkinter import filedialog
import sounddevice as sd
import soundfile as sf
import threading
import numpy as np
from datetime import datetime
import random
import os
import csv
class BookVoiceRecorderApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Book Voice Recorder")
        self.start_index=0
        self.upload_button = tk.Button(root, text="Upload Book", command=self.upload_book)
        self.upload_button.pack(pady=10)

        self.recording_frame = tk.Frame(root)

        self.start_button = tk.Button(self.recording_frame, text="Start", command=self.start_recording)
        self.start_button.pack(pady=10)

        self.stop_button = tk.Button(self.recording_frame, text="Stop", command=self.stop_recording, state=tk.DISABLED)
        self.stop_button.pack(pady=10)

        self.label = tk.Label(self.recording_frame, text="",font=('Times',30))
        self.label.pack(pady=10)

        self.repeat_button = tk.Button(self.recording_frame, text="Tazeden", command=self.display_same_words, state=tk.DISABLED)
        self.repeat_button.pack(pady=10)
        self.next_button = tk.Button(self.recording_frame, text="Indiki", command=self.display_next_words, state=tk.DISABLED)
        self.next_button.pack(pady=10)

        self.file_path = ""
        self.stop_recording_flag = False

    def upload_book(self):
        self.file_path = filedialog.askopenfilename(filetypes=[("Text files", "*.txt")])
        # You can add further validation or processing for the uploaded file if needed
        print(f"Book uploaded: {self.file_path}")

        self.upload_button.pack_forget()
        self.recording_frame.pack()
        self.display_next_words()

    def start_recording(self):
        self.start_button["state"] = tk.DISABLED
        self.stop_button["state"] = tk.NORMAL
        self.next_button["state"] = tk.DISABLED
        self.repeat_button["state"] = tk.DISABLED

        self.stop_recording_flag = False
        self.recording_thread = threading.Thread(target=self.record_audio)
        self.recording_thread.start()

    def stop_recording(self):
        self.start_button["state"] = tk.NORMAL
        self.stop_button["state"] = tk.DISABLED
        self.next_button["state"] = tk.NORMAL
        self.repeat_button["state"] = tk.NORMAL

        self.stop_recording_flag = True
    def display_same_words(self):
        csv_file_path = "dataset.csv"
        with open(csv_file_path, "r", newline="") as csv_file:
            reader=csv.reader(csv_file)
            data=[row for row in reader]
        r=data[len(data)-1][0]
        os.remove('voices/'+r)
        data=data[:-1]
        with open(csv_file_path, "w", newline="") as csv_file:
            csv_writer = csv.writer(csv_file)
            for d in data:
                csv_writer.writerow(d)
        
    def display_next_words(self):
        if not self.file_path:
            print("Please upload a book first.")
            return

        with open(self.file_path, 'r', encoding='utf-8') as file:
            words = file.read().lower().split()
        if len(words) < 6:
            print("Book should have at least 6 words.")
            return

        selected_words = ' '.join(words[self.start_index:self.start_index + 6])
        self.label["text"] = f"{selected_words}"
        self.next_button["state"] = tk.NORMAL
        self.repeat_button["state"] = tk.NORMAL
        self.start_index+=6

    def record_audio(self):
        # Adjust these parameters based on your requirements
        sample_rate = 44100
        channels = 2

        audio_data = []
        with sd.InputStream(samplerate=sample_rate, channels=channels, dtype="int16") as stream:
            print("Recording...")

            while not self.stop_recording_flag:
                block, overflowed = stream.read(sample_rate)  # Adjust the block size as needed
                if overflowed:
                    print("Warning: Input overflow")
                    continue

                audio_data.extend(block)  # Flatten the array

            print("Stopped recording.")

        now = str(datetime.now())
        now = now.replace('.', '')
        now = now.replace(' ', '')
        now = now.replace(':', '-')
        # Adjust the filename based on your requirements
        audio_file_path = f"voices/{now}.wav"
        sf.write(audio_file_path, audio_data, sample_rate)

        text=self.label["text"]
        text=text.replace('.','')
        print(text)
        csv_file_path = "dataset.csv"
        with open(csv_file_path, "a", newline="") as csv_file:
            csv_writer = csv.writer(csv_file)
            file_size_bytes = os.path.getsize(audio_file_path)
            csv_writer.writerow([f'{now}.wav', file_size_bytes,text])
        # self.display_next_words()
if __name__ == "__main__":
    root = tk.Tk()
    app = BookVoiceRecorderApp(root)
    root.mainloop()
