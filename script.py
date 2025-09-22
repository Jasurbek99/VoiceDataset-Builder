import tkinter as tk
from tkinter import filedialog
import sounddevice as sd
import soundfile as sf
import threading
import numpy as np
from datetime import datetime
class BookVoiceRecorderApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Book Voice Recorder")

        self.upload_button = tk.Button(root, text="Upload Book", command=self.upload_book)
        self.upload_button.pack(pady=10)

        self.start_button = tk.Button(root, text="Start Recording", command=self.start_recording)
        self.start_button.pack(pady=10)

        self.stop_button = tk.Button(root, text="Stop Recording", command=self.stop_recording, state=tk.DISABLED)
        self.stop_button.pack(pady=10)

        self.file_path = ""
        self.stop_recording_flag = False

    def upload_book(self):
        self.file_path = filedialog.askopenfilename(filetypes=[("Text files", "*.txt")])
        # You can add further validation or processing for the uploaded file if needed
        print(f"Book uploaded: {self.file_path}")

    def start_recording(self):
        if not self.file_path:
            print("Please upload a book first.")
            return

        self.start_button["state"] = tk.DISABLED
        self.stop_button["state"] = tk.NORMAL

        self.stop_recording_flag = False
        self.recording_thread = threading.Thread(target=self.record_audio)
        self.recording_thread.start()

    def stop_recording(self):
        self.start_button["state"] = tk.NORMAL
        self.stop_button["state"] = tk.DISABLED

        self.stop_recording_flag = True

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
        now=now.replace('.','')
        now=now.replace(' ','')
        now=now.replace(':','-')
        # Adjust the filename based on your requirements
        audio_file_path = f"voices/{now}.wav"
        sf.write(audio_file_path, audio_data, sample_rate)

        print(f"Recording saved: {audio_file_path}")

if __name__ == "__main__":
    root = tk.Tk()
    app = BookVoiceRecorderApp(root)
    root.mainloop()
