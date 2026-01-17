from deep_translator import GoogleTranslator
from pydub import AudioSegment
import pygame
import time
from gtts import gTTS

def get_language_code(language):
    language_codes = {
        "English": "en",
        "Spanish": "es",
        "French": "fr",
        "German": "de",
        "Chinese": "zh-cn",
        "Arabic": "ar"
    }
    return language_codes.get(language, "en")

def translator(lang1,lang2,text):
    translation = GoogleTranslator(source=get_language_code(lang1), target=get_language_code(lang2)).translate(text)
    return translation


def play_audio(txt,lang):
    text_to_speech(txt,lang)
    pygame.init()
    pygame.mixer.init()
    try:
        pygame.mixer.music.load("application\\answers\\answer.mp3")
        pygame.mixer.music.play()
        while pygame.mixer.music.get_busy():
            time.sleep(1)

    except pygame.error as e:
        print(f"Error playing audio: {e}")
    pygame.quit()
    
def text_to_speech(text, language, file_name='application\\answers\\answer.mp3'):
    tts = gTTS(text=text, lang=get_language_code(language), slow=False)
    tts.save(file_name)
    return file_name


