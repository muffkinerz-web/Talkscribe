import pytest
from project.project import highlight_keyword, text_extract, audio_extract


#highlight function
def test_highlight_keyword():
    #normal case
    text = "Hello world"
    keyword = "world"
    result = highlight_keyword(text, keyword)
    assert "<mark>world</mark>" in result

    #keyword not present
    text = "Hello there"
    keyword = "world"
    result = highlight_keyword(text, keyword)
    assert result == text


#check audio_extract, just checks ouput type, if audio or not
def test_audio_extract():
    #create fake audio file
    class TestAudioFile:
        name = "song.mp3"
        def getbuffer(self):
            return b""

    file = TestAudioFile()
    result = audio_extract(file)
    assert result == "song.mp3"




#checks to see if theres an audio file
def test_text_extract():
    try:
        text_extract("not_a_file.wav")
    except FileNotFoundError:
        pass
    else:
        assert False, "FileNotFoundError not raised"
