# Audio Transcription and Search App
#### Video Demo: https://youtu.be/rZeSC8IkqEQ
#### Description:

This project is a Streamlit web application designed to transcribe audio files and allow users to search for specific words or phrases within those transcriptions. The goal of this app is to provide a simple and interactive interface for processing audio content, making it easier to extract and locate information from recordings such as lectures, podcasts, interviews, or personal voice notes.

---

### Overview

The app is built using Python and Streamlit, leveraging the Vosk speech recognition library to convert spoken audio into text. Users can upload audio files in WAV format, and the app will process these files to generate accurate transcriptions. Once the transcription is complete, users can type in keywords or phrases, and the app will highlight the matching segments, making navigation through the audio content faster and more efficient.

This project demonstrates the integration of file handling, real-time processing, and interactive search functionality within a web application. It is a practical example of how speech-to-text technologies can be combined with a modern interface to enhance usability and productivity.

---

### Project Structure

| File               | Description                                                                 |
|--------------------|-----------------------------------------------------------------------------|
| `project.py`        | The main application file. It handles file uploads, transcribes audio using the Vosk library, displays results, and manages the user interface. |
| `test_project.py`   | Contains unit tests for validating the transcription and search functions to ensure correctness and reliability. |
| `requirements.txt`  | Lists all Python dependencies needed to run the project, including Streamlit and Vosk. |
| `vosk-model-small-en-us-0.15/`  | The Vosk library itself is installed via `pip install vosk`. |

---

### How It Works

1. **User Upload:** The user uploads a WAV audio file through the Streamlit interface.
2. **Transcription:** The app processes the audio file using the Vosk speech recognition model, generating a text transcription.
3. **Search Functionality:** Users can type words or phrases in the search box, and the app highlights all occurrences in the transcription.
4. **Output:** The transcribed text and highlighted search results are displayed interactively on the web page, allowing the user to easily read or navigate the content.

The app is designed to be lightweight and user-friendly, with a focus on providing clear feedback to the user and fast processing times.

---

### Design Choices

During development, I considered several approaches for audio transcription. I initially explored cloud-based APIs but chose Vosk because it is open-source, works offline, and integrates seamlessly with Python. I also debated different ways to implement the search functionality and opted for real-time highlighting within the Streamlit interface for immediate user feedback. This decision ensures that the app remains responsive and interactive without requiring additional downloads or external services.

Unit testing was added via `test_project.py` to verify that transcription and search functions work as expected. This ensures reliability and allows for easier debugging and future improvements.

---

### Future Improvements

Potential improvements for this project include:
- Support for additional audio formats beyond WAV, such as MP3.
- More advanced search options, including regular expressions.
- Timestamped transcriptions to allow direct playback from search results.
- A more polished user interface with better visual design and accessibility.
- Improved UX to display all errors and feedback directly within the Streamlit interface instead of relying on the command line.
- Integration of user notifications and progress indicators for long transcriptions.

---

### Acknowledgments

This project was developed as part of the CS50P course. I learned a lot about app development, audio processing, unit testing, and integrating third-party Python libraries to build a functional and practical application.
