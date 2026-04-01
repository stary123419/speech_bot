from gtts import gTTS
from pydub import AudioSegment
from pathlib import Path
import os

voice_path = Path("data")
voice_path.mkdir(exist_ok=True)
voice_mp3_path = Path(f"{voice_path}/voice.mp3")
voice_ogg_path = Path(f"{voice_path}/voice.ogg")

def text_to_voice(text):
    tts = gTTS(text=text, lang='ru')
    tts.save(voice_mp3_path)
    # Конвертация из mp3 в ogg
    sound = AudioSegment.from_file(voice_mp3_path, format="mp3")
    sound.export(voice_ogg_path, format="ogg")
    return voice_ogg_path