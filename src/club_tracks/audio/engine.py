
import soundfile as sf
import numpy as np
import sounddevice as sd


class AudioEngine:
    def __init__(self):
        self.is_playing = False
        self.is_loaded = False
        self.tracks = []
        self.sample_rate = None
        self.cursor = 0
        self.is_paused = False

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

    def mix(self, start_frame, frames):
        output = np.zeros(
            (frames, 2),
            dtype="float32"
        )

        solo_active = any(
            track["solo"] for track in self.tracks
        )

        for track in self.tracks:
            if solo_active and not track["solo"]:
                continue

            if not solo_active and track["mute"]:
                continue

            audio = track["audio"]
            segment = audio[start_frame:start_frame + frames]

            available_frames = len(segment)

            if available_frames == 0:
                continue

            output[:available_frames] += (
                segment * track["volume"]
            )

        return np.clip(output, -1.0, 1.0)

    def reset(self):
        self.cursor = 0
        self.is_playing = False
        self.is_paused = False

    def audio_callback(self, outdata, frames, time_info, status):

        if not self.is_playing or self.is_paused:
            outdata.fill(0)
            return

        mixed_audio = self.mix(
            self.cursor,
            frames
        )

        available_frames = min (
            frames,
            len(mixed_audio)
        )

        outdata[:] = mixed_audio

        self.cursor += available_frames

        total_frames = max(
            len(track["audio"]) for track in self.tracks
        )

        if self.cursor >= total_frames:
            self.is_playing = False
            self.cursor = 0
            raise sd.CallbackStop

     # O OutputStream mantém a comunicação contínua com a saída de áudio do computador.
    def play(self):
            if not self.tracks:
                raise RuntimeError("Nenhuma faixa carregada.")

            if self.is_playing:
                return

            self.is_playing = True
            self.is_paused = False

            self.stream = sd.OutputStream(
                samplerate=self.sample_rate,
                channels=2,
                dtype="float32",
                callback=self.audio_callback,
                blocksize=512
            )

            self.stream.start()

        # Esse método encerra a comunicação com o dispositivo e libera o recurso de áudio.
    def close(self):
                if hasattr(self, "stream"):
                    if self.stream.active:
                        self.stream.stop()
                    
                    self.stream.close()

                self.is_playing = False
                self.is_paused = False    
            
                    