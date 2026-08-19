from pydantic import BaseModel

class AudioOutput(BaseModel):
    segment_id: str
    audio_file_path: str
    duration_sec: float
    voice_profile: str
    background_music_path: str
