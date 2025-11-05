import os
from ..configs import configs
from gtts import gTTS

class TTSClient:
    def __init__(self, lang: str = "en"):
        self.lang = lang # en, zh-CN, ja, ko, ru

    def generate_speech(self, text: str, output_path: str):
        folder_path = os.path.join(configs.APP_STORAGE_DIR, "tts", "Default")
        os.makedirs(folder_path, exist_ok=True)

        output_path = os.path.join(folder_path, f"{output_path}.wav")

        tts = gTTS(text=text, lang=self.lang)
        tts.save(output_path)

        return output_path