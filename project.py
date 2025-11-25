import subprocess                            #run external commands (like ffmpeg)
import os                                    #file path handling
import streamlit as st                       #web UI
import wave                                  #read audio files
import json                                  #json output from vosk
from vosk import Model, KaldiRecognizer      #speech to text recognition
import re                                    #regular expressions


def main():
    st.title("Talkscribe") #title of the web app


#file uploader for audio/video files
    video_file = st.file_uploader("Upload a file", type=["mp4", "mov", "avi", "mp3", "wav", "m4a"])



    if video_file:
        #extract adio from uploaded file
        audio_path = audio_extract(video_file)
        if audio_path:
            text = text_extract(audio_path)

            #input box for searching a keyword
            keyword = st.text_input("Search for a word in the transcript")

            #if a user enters a keyword
            if keyword:
                #counts the number of times the keword appears
                count = text.lower().count(keyword.lower())
                st.write(f"**The word '{keyword}' appears {count} time(s).**")

                #highlights the keyword in the transcript
                highlighted_text = highlight_keyword(text, keyword)
            else:
                #plain text if no keyowrd
                highlighted_text = text

            #display transcript
            st.markdown(f"<div style='white-space: pre-wrap'>{highlighted_text}</div>", unsafe_allow_html=True)




def audio_extract(file):
    """
    Extract audio from uploaded file.
    If audio file is already in wav/mp3/m4a, returns it directly.
    If it's a video file, converts it to mono 16kHz WAV using ffmpeg.
    """
    file_name = file.name

    #saves upload file to disk
    with open(file.name, "wb") as f:
        f.write(file.getbuffer())

    ext = os.path.splitext(file_name)[1].lower()

    #if the file is already an audio file, just return it
    if ext in [".mp3", ".wav", ".m4a"]:
        return file_name

    else:
        #converts video to WAV
        audio_name = os.path.splitext(file_name)[0] + ".wav"

        result = subprocess.run([
            "ffmpeg", "-i", file_name, "-ac", "1", "-ar", "16000", audio_name
                ])
        if result.returncode == 0:
            #allows user to download extracted audio
            with open(audio_name, "rb") as f:
                st.download_button(
                label="Download Audio",
                data=f,
                file_name=audio_name,
                mime="audio/wav"
                    )
            return audio_name
        else:
            st.error("Audio extraction failed")
            return None





def text_extract(audio_path, model_path="vosk-model-small-en-us-0.15"):
    """
    Transcribe audio to text using Vosk speech recognition.
    Requires mono PCM WAV audio at 16kHz or 8kHz.
    """

    #load vosk model
    model = Model(model_path)

    wf = wave.open(audio_path, "rb")

    #check audio format
    if wf.getnchannels() != 1 or wf.getsampwidth() != 2 or wf.getframerate() not in [16000, 8000]:
        raise ValueError("Audio file must be WAV format mono PCM with 16kHz or 8kHz sample rate")

    rec = KaldiRecognizer(model, wf.getframerate())
    result_text = ""

    #read audio in chunks and transcribe
    while True:
        data = wf.readframes(4000)
        if len(data) == 0:
            break
        if rec.AcceptWaveform(data):
            result = json.loads(rec.Result())
            result_text += result.get("text", "") + " "

    #append final transcription result
    final_result = json.loads(rec.FinalResult())
    result_text += final_result.get("text", "")

    wf.close()
    return result_text.strip().capitalize()








def highlight_keyword(text, keyword):
    """
    Highlights all occurrences of the keyword in the transcript.
    Uses HTML <mark> tag for highlighting.
    Case-insensitive search.
    """
    highlighted = re.sub(f"({keyword})", r"<mark>\1</mark>", text, flags=re.IGNORECASE)
    return highlighted


if __name__ == "__main__":
    main()
