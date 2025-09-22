# VoiceDataset-Builder

**VoiceDataset-Builder** is a desktop application to help you create a dataset of voice recordings from books or any text. Upload a `.txt` file, record yourself reading the text, and automatically save both the audio files and metadata for each recording.

---

## Features

* Upload a book or text file (`.txt`)
* Display a few words at a time to read
* Start and stop recording your voice
* Save recordings automatically in the `voices` folder
* Store metadata in `dataset.csv` including:

  * Filename
  * File size
  * Text that was read
* Repeat or delete the last recording if needed

---

## Requirements

* Python 3.7 or higher
* Required Python packages:

```bash
pip install sounddevice soundfile numpy
```

* Tkinter is included with Python by default.

---

## How to Use

1. Clone or download this project.
2. Make sure there’s a folder named `voices` in the project directory (audio files will be saved here).
3. Run the app:

```bash
python voice_dataset_builder.py
```

4. Click **Upload Book** and select a `.txt` file.
5. The first few words will appear on the screen.
6. Click **Start** to begin recording and read the displayed words.
7. Click **Stop** to finish recording. The audio file is saved automatically.
8. Click **Indiki** to move to the next set of words, or **Tazeden** to redo the last recording.
9. Repeat until the dataset is complete.

---

## Notes

* Each recording is saved as a `.wav` file with a timestamped filename.
* Metadata is stored in `dataset.csv` for easy tracking.
* Ensure your microphone is connected and working properly.

---

## Future Improvements

* Add playback functionality to review recordings
* Support different languages and text segmentation
* Integrate with AI models for automatic speech-to-text validation

---

## License

This project is open source and free to use.

