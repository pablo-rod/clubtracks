
import soundfile as sf


class AudioEngine:
    def __init__(self):
        self.is_playing = False
        self.is_loaded = False
        self.tracks = []
        self.sample_rate = None

    def load_track(self, file_path):
        audio_data, sample_rate = sf.read(
            file_path,
            dtype="float32",
            always_2d=True
        )

        if self.sample_rate is None:
            self.sample_rate = sample_rate

        elif sample_rate != self.sample_rate:
            raise ValueError(
                "Todas as faixas precisam ter o mesmo sample rate."
            )

        track = {
            "name": file_path,
            "audio": audio_data,
            "volume": 1.0,
            "mute": False,
            "solo": False
        }

        self.tracks.append(track)
        self.is_loaded = True

        return len(self.tracks) - 1
