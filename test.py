from app.core.facades.tts_client import TTSClient
from app.core.facades.rvc_patched import RVCPatched

tts = TTSClient("en")
rvc = RVCPatched("Tamamo")

generated_speech_filepath = tts.generate_speech("hello, how are you", "asd")
cloned_voice_filepath = rvc.clone_speech(generated_speech_filepath, "asd")

tts2 = TTSClient("ja")
rvc2 = RVCPatched("Tamamo")

generated_speech_filepath2 = tts2.generate_speech("こんにちは, お元気ですか", "asd1")
cloned_voice_filepath2 = rvc2.clone_speech(generated_speech_filepath2, "asd1")