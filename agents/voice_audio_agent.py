from .base_agent import BaseAgent
from .schemas.audio import AudioOutput

class VoiceAudioAgent(BaseAgent):
    def __init__(self):
        super().__init__("VoiceAudio")
        
    async def execute(self, input_data: dict) -> dict:
        audio = AudioOutput(
            segment_id="seg_01",
            audio_file_path="/outputs/audio_01.mp3",
            duration_sec=15.0,
            voice_profile="Marcus",
            background_music_path="/outputs/bgm_01.mp3"
        )
        self.cost += 0.5
        return audio.model_dump()
